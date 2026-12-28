"""Cross-check runner output, documented identities and comparable gcov metrics."""
from collections import Counter
from pathlib import Path
import csv
import json
import re
import subprocess
import sys

out, base = map(Path, sys.argv[1:])
docs = Path("docs/testing")
proof = docs / "evidencias"
minimum = {"regressao": 40, "ampliada": 2330, "memoria": 38, "editor": 69, "sanitizers": 9}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return path.read_text(encoding="utf-8")


def passes(data):
    return Counter(line for line in data.splitlines() if line.startswith(("PASS ", "PASS: ")))


def validate_catalog():
    subprocess.run(["sha256sum", "--quiet", "-c", "SHA256SUMS"], cwd=proof, check=True)
    pages = {}
    cases = {}
    counts = Counter()
    logs = {key: read(proof / (key + ".txt")).splitlines() for key in minimum}
    table = proof / "rastreabilidade.tsv"
    for row in csv.DictReader(read(table).splitlines(), delimiter="\t"):
        scenario, case = row["CEN"], row["CT"]
        require(case not in cases and case and scenario, f"ID inválido ou repetido: {case}")
        require(row["Ficha"] == f"cenarios/{scenario}.md#{case.lower()}", case)
        if scenario not in pages:
            content = read(docs / "cenarios" / (scenario + ".md"))
            parts = re.split(r"^## (CT-\d+)$", content, flags=re.M)
            pages[scenario] = dict(zip(parts[1::2], parts[2::2]))
            require(len(pages[scenario]) == len(parts)//2, f"CT duplicado em {scenario}")
        card = pages[scenario][case]
        for field in ("Descrição", "Funcionalidade", "Objetivo", "Pré-condições", "Reprodução",
                      "### Entrada", "### Saída esperada", "### Saída obtida", "Tolerância",
                      "Status **Aprovado**", row["Código"], row["Log"], row["Captura"]):
            require(field and field in card, f"{case}: campo ou vínculo ausente: {field}")
        log, number = row["Log"].split(".txt#L")
        label = logs[log][int(number)-1]
        require(int(number) > 0 and (label.startswith("PASS") or
                (log == "editor" and label.endswith("snippet and empty document tests passed"))), case)
        cases[case] = (scenario, log, label)
        counts[log] += 1
    require(sum(map(len, pages.values())) == len(cases) and len(pages) >= 137, "Catálogo incompleto")
    old = base / table
    if not old.exists():
        old = base / "docs/testes/evidencias/rastreabilidade.tsv"
    require(old.exists(), "Baseline traceability catalog missing")
    if old.exists():
        for row in csv.DictReader(read(old).splitlines(), delimiter="\t"):
            require(row["CT"] in cases and cases[row["CT"]][0] == row["CEN"],
                    "Identidade removida: " + row["CT"])
    return counts, cases


def validate_results(counts, cases):
    for key, floor in minimum.items():
        data = read(out / (key + ".log"))
        expected = passes(read(proof / (key + ".txt")))
        actual = passes(data)
        require(not re.search(r"^\s*(FAIL|SKIP|XFAIL|TODO)\b", data, re.M | re.I),
                f"Falha ou caso ignorado em {key}")
        require(actual == expected, f"{key}: faltam {expected-actual}, adicionais {actual-expected}")
        mapped = Counter(label for _, suite, label in cases.values()
                         if suite == key and label.startswith("PASS"))
        require(mapped == actual, f"Casos sem vínculo em {key}")
        total = actual.total()
        if key == "editor":
            summaries = re.findall(r"^(\d+)/(\d+) .*tests passed$", data, re.M)
            require(len(summaries) == 3 and all(a == b for a, b in summaries), "Editor incompleto")
            # Four sequential document events share the snippets summary.
            total = sum(int(a) for a, _ in summaries)
            require(total == actual.total()+4, "Eventos de documento ausentes")
        require(total == counts[key] and total >= floor, f"{key}: {total} de {counts[key]}")
        print(f"{key}: {total}/{total}")
    for key in ("ampliada", "estresse"):
        result = json.loads(read(out / key / "results.json"))
        items = result["results"]
        names = Counter("PASS: "+item["category"]+"/"+item["name"] for item in items)
        require(result["failed"] == 0 and result["passed"] == result["total"] ==
                len(items) == counts["ampliada"] and all(item["passed"] for item in items)
                and names == passes(read(out / "ampliada.log")), f"{key}: execução parcial")
    for file, key in (("suite", "ampliada"), ("test-memory", "memoria")):
        records = [json.loads(x) for x in read(out / (file+".jsonl")).splitlines()]
        require(len(records) == counts[key] and all("code" in x for x in records),
                f"Captura incompleta: {file}")
    print(f"Total obrigatório: {counts.total()} verificações. Estresse adicional validado.")


def coverage(revision):
    report = json.loads(read(out / ("cobertura-"+revision) / "resumo.json"))
    metrics = {}
    for key, source in (("depois", "akdlangc.cpp"), ("runtime", "runtime.c")):
        for kind, prefix in (("linhas", "Lines executed"), ("branches", "Taken at least once")):
            value = re.search(r"^"+prefix+r":([0-9.]+)%", report[key], re.M)
            require(value, f"Falta cobertura de {source} {kind}")
            metrics[source+" "+kind] = float(value[1])
    return metrics


before, after = coverage("base"), coverage("pr")
drops = [key for key in before if after[key] < before[key]]
comparison = {"base": before, "pr": after, "quedas": drops}
(out / "comparacao.json").write_text(json.dumps(comparison, indent=2))
print(comparison)
counts, cases = validate_catalog()
validate_results(counts, cases)
changes = read(out / "alteracoes.txt").splitlines()
if drops:
    require(any(p.startswith("docs/testing/cobertura/") and p.endswith(".md") and
                Path(p).is_file() and all(k in read(Path(p)) for k in drops) for p in changes),
            "Queda de cobertura sem investigação registrada: "+str(drops))
    print("Revisão técnica da justificativa obrigatória:", drops)

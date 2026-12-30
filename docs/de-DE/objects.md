# Klassen und Instanz-Callbacks

[🇺🇸 English](../en/objects.md) · [🇧🇷 Português (Brasil)](../pt-BR/objects.md) · [🇪🇸 Español](../es-ES/objects.md) · [🇫🇷 Français](../fr-FR/objects.md) · [🇩🇪 Deutsch](../de-DE/objects.md) · [🇯🇵 日本語](../ja-JP/objects.md) · [🇨🇳 简体中文](../zh-CN/objects.md)

Verwenden Sie [das Beispiel](../../examples/oop/callback.akdl), um eine Instanzmethode über einen typisierten Funktionsparameter aufzurufen. Es gibt 42 aus.

Deklarieren Sie eine Klasse mit `CLASS` und `::ECLASS`, erstellen Sie eine Instanz mit `NEW` und greifen Sie innerhalb von Methoden über `this` auf deren Felder zu. Verwenden Sie `PRIVATE` für interne Felder und `PUBLIC` für Operationen, die Aufrufenden zur Verfügung stehen.
Eine abgeleitete Klasse verwendet `EXTENDS` und kann eine `VIRT`-Methode mit `OVRD` überschreiben. Eine Schnittstelle verwendet `INTF` und `::EINTF`. Klassen deklarieren ihre Verträge mit `IMPL`.

Übergeben Sie `$VR_A.Fcc_APLICAR` an einen kompatiblen `FBACK`-Parameter. Das Empfängerobjekt muss zugänglich und ungleich NULL sein. Dynamische Bindung wählt seine tatsächliche Implementierung aus. Das Aufrufen oder Weiterreichen des Parameters hält dieses Objekt bis zur Rückkehr aus dem umgebenden Aufruf am Leben. Der Parameter darf nicht außerhalb dieses Aufrufs in einem Feld gespeichert oder als Rückgabewert weitergereicht werden. Statische Methoden und eigenständige Funktionen bleiben gültig. Überladungen unterscheiden sich durch die Anzahl ihrer Argumente.

Siehe die [SQLite-Anwendung](../../examples/oop/cadastro.akdl) und die [Leistungs- und GC-Messungen (Original)](../POO-15-18.md).

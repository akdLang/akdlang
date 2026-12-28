/* Biblioteca de exemplo para IMPORT_LIB. Consulte examples/nativa.akdl. */
#include <stdint.h>

double juros(double capital, double taxa) { return capital * taxa; }

int64_t parcelas(double total, double valor) { return (int64_t)((total + valor - 1) / valor); }

const char *situacao(_Bool pago) { return pago ? "pago" : "em aberto"; }

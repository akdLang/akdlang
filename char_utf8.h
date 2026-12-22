#ifndef AKDLANG_CHAR_UTF8_H
#define AKDLANG_CHAR_UTF8_H
#include <stdint.h>
#include <stddef.h>

static inline int char_scalar(uint64_t v) {
    return v <= 0x10ffff && (v < 0xd800 || v > 0xdfff);
}

/* One scalar, shortest form only. Zero means a valid but incomplete prefix.
   Negative means invalid, including a prefix that cannot be completed. */
static inline int char_decode(const unsigned char *s, size_t n, uint32_t *out) {
    if (!n) return 0;
    unsigned first = s[0];
    if (first < 0x80) { *out = first; return 1; }
    if (first < 0xc2 || first > 0xf4) return -1;
    int width = first < 0xe0 ? 2 : first < 0xf0 ? 3 : 4;
    uint32_t cp = first & (0x7fU >> width);
    for (int i = 1; i < width; ++i) {
        if ((size_t)i >= n) return 0;
        unsigned b = s[i];
        if ((b & 0xc0) != 0x80) return -1;
        if (i == 1 && ((first == 0xe0 && b < 0xa0) ||
                       (first == 0xed && b >= 0xa0) ||
                       (first == 0xf0 && b < 0x90) ||
                       (first == 0xf4 && b >= 0x90))) return -1;
        cp = (cp << 6) | (b & 0x3f);
    }
    *out = cp;
    return width;
}

/* Only canonical values enter the scalar ABI. No NUL terminator here. */
static inline size_t char_encode(unsigned char *out, uint32_t cp) {
    if (cp < 0x80) { out[0] = (unsigned char)cp; return 1; }
    int width = cp < 0x800 ? 2 : cp < 0x10000 ? 3 : 4;
    for (int i = width - 1; i > 0; --i) {
        out[i] = 0x80 | (cp & 0x3f);
        cp >>= 6;
    }
    out[0] = (width == 2 ? 0xc0 : width == 3 ? 0xe0 : 0xf0) | cp;
    return (size_t)width;
}
#endif

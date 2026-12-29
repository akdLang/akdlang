# Run from the repository root with make -f compiler/Makefile -j2.
out := .build/compiler
sources := akdlangc.cpp $(wildcard compiler/*.cpp compiler/*/*.cpp)
objects := $(addprefix $(out)/,$(sources:.cpp=.o))
flags := -MMD -MP -I$(out)
.DEFAULT_GOAL := all
.DELETE_ON_ERROR:
.PHONY: all
all: $(out)/akdlangc

$(out)/akdlangc: $(objects)
	$(CXX) -static -s $^ -o $@

$(out)/%.o: %.cpp | $(out)/runtime_blob.h
	@mkdir -p $(@D)
	$(CXX) $(flags) -DAKD_SEPARATE -std=c++17 -O2 -c $< -o $@

$(out)/runtime_blob.h: $(out)/runtime $(out)/runtime_native embutir-runtime.py
	python3 embutir-runtime.py $(word 1,$^) $(word 2,$^) > $@

$(out)/runtime: runtime.c
	@mkdir -p $(@D)
	$(CC) -MMD -MP -MF $@.d -MT $@ -std=c11 -O2 -static -fno-pie -no-pie $< -lgmp -lm -o $@

$(out)/runtime_native: runtime_native.c
	@mkdir -p $(@D)
	$(CC) -MMD -MP -MF $@.d -MT $@ -std=c11 -O2 -fno-pie -no-pie $< -l:libgmp.a -lm -ldl -o $@

-include $(objects:.o=.d) $(out)/runtime.d $(out)/runtime_native.d

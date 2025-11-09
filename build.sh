#!/bin/bash

set -e

mkdir -p p3

cargo build --release --manifest-path compression-middleware/Cargo.toml --target wasm32-wasip2

rm -rf temp
mkdir -p temp

.venv/bin/componentize-py -d wit -w wasi:http/proxy@0.3.0-rc-2025-09-16 bindings temp/bindings

MYPYPATH=$(pwd)/temp/bindings .venv/bin/mypy --strict -m business-logic

.venv/bin/componentize-py -d wit -w wasi:http/proxy@0.3.0-rc-2025-09-16 componentize business-logic -o temp/logic.wasm

cp ./target/wasm32-wasip2/release/compression_middleware.wasm temp/middleware.wasm

wasm-tools compose --skip-validation temp/middleware.wasm -d temp/logic.wasm -o p3/composed.wasm

# rm -rf temp



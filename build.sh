#!/bin/bash

set -e

mkdir -p p3

cargo build --release --manifest-path compression-middleware/Cargo.toml --target wasm32-wasip2

cargo build --release --manifest-path business-logic/Cargo.toml --target wasm32-wasip2 

rm -rf temp
mkdir -p temp
cp ./target/wasm32-wasip2/release/compression_middleware.wasm temp/middleware.wasm
cp ./target/wasm32-wasip2/release/business_logic.wasm temp/logic.wasm

wasm-tools compose --skip-validation temp/middleware.wasm -d temp/logic.wasm -o p3/composed.wasm

rm -rf temp



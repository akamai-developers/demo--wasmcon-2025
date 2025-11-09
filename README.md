# wasmcon 2025 demo

## Build

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install componentize-py==0.19.1 mypy==1.18.2
spin build
```

## Running and testing

```bash
spin up
```

### Testing middleware decoding

Sending a request with no compression

```bash
curl localhost:3000 --data-binary @data.txt
```

```bash
curl localhost:3000 -H "Content-Encoding: deflate" --data-binary @data.deflate
```

We can see the size logged by the business logic component is the same in both cases.

### Testing middleware encoding

Getting uncompressed response.

```bash
curl localhost:3000 --data-binary @data.txt
```

Getting compressed response. 

```bash
curl localhost:3000 -H "Accept-Encoding: deflate" --compressed --data-binary @data.txt
```

## Regenerating deflated data 

```bash
python3 data_generator.py
```

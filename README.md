# wasmcon 2025 demo

## Build

```bash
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

Getting compressed response. (this does not work) where you can see the logs say the bytes were passed to the encode but the control never gets to th `encoder.finish()`

```bash
curl localhost:3000 -H "Accept-Encoding: deflate" --compressed --data-binary @data.txt
```

## Regenerating deflated data 

```bash
python3 data_generator.py
```
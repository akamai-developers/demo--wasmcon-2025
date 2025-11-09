import componentize_py_async_support
import wit_world

from componentize_py_async_support.futures import FutureReader
from componentize_py_async_support.streams import ByteStreamReader, ByteStreamWriter
from componentize_py_types import Ok, Result
from wit_world import exports
from wit_world.imports.wasi_http_types import (ErrorCode, Fields, Request, Response)


class Handler(exports.Handler):
    async def handle(self, request: Request) -> Response:
        headers = request.get_headers().copy_all()
        body, trailers = Request.consume_body(request, unit_future())
        
        tx, rx = wit_world.byte_stream()
        componentize_py_async_support.spawn(pipe_uppercase(body, tx))
        
        return Response.new(
            Fields.from_list(list(filter(lambda pair: pair[0] == "content-type", headers))),
            rx,
            trailers
        )[0]


async def pipe_uppercase(rx: ByteStreamReader, tx: ByteStreamWriter) -> None:
    with tx, rx:
        while not (rx.writer_dropped or tx.reader_dropped):
            await tx.write_all(bytes(str(await rx.read(16 * 1024), "utf-8").upper(), "utf-8"))


def unit_future() -> FutureReader[Result[None, ErrorCode]]:
    return wit_world.result_unit_wasi_http_types_error_code_future(lambda: Ok(None))[1]


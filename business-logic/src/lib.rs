use spin_sdk::http_wasip3::wasip3::{
    exports::http::handler::Guest,
    http::{
        proxy,
        types::{ErrorCode, Request, Response},
    },
    wit_bindgen::StreamResult,
    wit_future, wit_stream,
};
use wit_bindgen_rt::async_support;

struct Component;

proxy::export!(Component);

impl Guest for Component {
    /// Return a response which echoes the request headers, body, and trailers.
    async fn handle(request: Request) -> Result<Response, ErrorCode> {
        let headers = request.get_headers();
        let (body, trailers) = Request::consume_body(request, wit_future::new(|| Ok(())).1);

        let (mut writer, reader) = wit_stream::new();

        async_support::spawn(async move {
            let mut body_rx = body;
            let mut chunk = Vec::with_capacity(1024);
            println!("inside async spawn");

            loop {
                let (status, buf) = body_rx.read(chunk).await;
                println!("Status {:#?}", status);
                chunk = String::from_utf8_lossy(&buf)
                    .to_uppercase()
                    .as_bytes()
                    .to_vec();
                match status {
                    StreamResult::Complete(_) => {
                        chunk = writer.write_all(chunk).await;
                        assert!(chunk.is_empty());
                    }
                    StreamResult::Dropped => break,
                    StreamResult::Cancelled => unreachable!(),
                }
            }

            drop(writer);
        });

        Ok(Response::new(headers, Some(reader), trailers).0)
    }
}

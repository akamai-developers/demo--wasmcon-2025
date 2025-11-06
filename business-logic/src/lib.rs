use anyhow::Result;
use spin_sdk::http_wasip3::{body::IncomingBodyExt, IntoResponse, Request};

#[spin_sdk::http_wasip3::http_service]
async fn handle(request: Request) -> Result<impl IntoResponse> {
    let body = request.into_body();
    let data = body.bytes().await?;

    println!("receieved {} bytes", data.len());

    let text = String::from_utf8_lossy(&data);
    let converted = text.to_uppercase();

    println!("Business logic executed");

    Ok(converted)
}

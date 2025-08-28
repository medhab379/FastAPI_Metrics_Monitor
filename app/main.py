import asyncio
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
import logging
from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fastapi-app")

app = FastAPI()
Instrumentator().instrument(app).expose(app)

# Tracing
resource = Resource(attributes={"service.name": "fastapi-app"})
provider = TracerProvider(resource=resource)
processor = BatchSpanProcessor(
    OTLPSpanExporter(endpoint="tempo:4317", insecure=True)
)
provider.add_span_processor(processor)
trace.set_tracer_provider(provider)
tracer = trace.get_tracer(__name__)
FastAPIInstrumentor.instrument_app(app, tracer_provider=provider)

@app.get("/ping")
async def ping():
    logger.info("Received ping request")
    with tracer.start_as_current_span("ping-span"):
        await asyncio.sleep(0.05)
        return {"message": "pong"}

@app.get("/slow")
async def slow():
    logger.info("Received slow request")
    with tracer.start_as_current_span("slow-span"):
        await asyncio.sleep(0.3)
        return {"message": "slow response"}

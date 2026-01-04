import logging
import apache_beam as beam
from datetime import datetime

# 1. Generate a Unique Job Name (or pass it via options)
job_name = f"pipeline-run-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
log_filename = f"{job_name}.log"

# 2. Configure Logging to write to a FILE
# This ensures logs are saved even after the terminal closes.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_filename), # Write to file (Production Requirement)
        logging.StreamHandler()            # Also print to terminal (Optional)
    ]
)

logging.info(f"Starting Job: {job_name}")

# --- Your Pipeline Code ---
class LogData(beam.DoFn):
    def process(self, element):
        logging.info(f"Processing item: {element}")
        yield element

with beam.Pipeline() as p:
    (
        p 
        | beam.Create([1, 2, 3]) 
        | beam.ParDo(LogData())
    )

logging.info(f"Job {job_name} finished successfully.")
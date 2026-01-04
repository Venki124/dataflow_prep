import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions

# Creating the instance of the pipeline options class
beam_options = PipelineOptions(
    runner="DirectRunner",
#   project='my-project-id',
    job_name='my_first_option_setting_pipeline',
    temp_location='./temp'
)

# it takes the parameters as --<option>=<value>

with beam.Pipeline(options=beam_options) as p:
    pass
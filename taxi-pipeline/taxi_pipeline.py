import dlt
import requests


@dlt.resource(name="taxi_trips")
def taxi_trips_resource():
    base_url = "https://us-central1-dlthub-analytics.cloudfunctions.net/data_engineering_zoomcamp_api"
    page = 1

    while True:
        response = requests.get(base_url, params={"page": page})
        response.raise_for_status()
        data = response.json()

        # Stop when empty page returned
        if not data:
            break

        yield data
        page += 1


@dlt.source
def taxi_pipeline_source():
    yield taxi_trips_resource()


pipeline = dlt.pipeline(
    pipeline_name="taxi_pipeline",
    destination="duckdb",
    refresh="drop_sources",
    progress="log",
)


if __name__ == "__main__":
    load_info = pipeline.run(taxi_pipeline_source())
    print(load_info)
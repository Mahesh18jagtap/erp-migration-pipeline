import subprocess
from utils.logger import logger

logger.info("Pipeline Started")

print("=" * 50)
print("ERP Migration Pipeline Started")
print("=" * 50)

steps = [
    ("Ingestion", "python ingestion/ingest.py"),
    ("Silver Transform", "python transformations/silver_transform.py"),
    ("Validation", "python validation/validate.py"),
    ("Gold Transform", "python transformations/gold_transform.py"),
]

for step_name, command in steps:

    print(f"\nRunning: {step_name}")

    logger.info(f"Started: {step_name}")

    result = subprocess.run(
        command,
        shell=True
    )

    if result.returncode != 0:

        logger.error(f"Failed: {step_name}")

        print(f"❌ Failed: {step_name}")
        break

    logger.info(f"Completed: {step_name}")

    print(f"✅ Completed: {step_name}")

logger.info("Pipeline Finished")

print("\nPipeline Finished")
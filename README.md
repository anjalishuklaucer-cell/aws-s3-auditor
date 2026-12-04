# AWS S3 Auditor

A Python script that scans the S3 buckets in an AWS account and flags risky settings.

## What it checks

- **Public access block:** warns if a bucket does not fully block public access.
- **Versioning:** warns if versioning is not enabled, so a deleted or overwritten object cannot be recovered.

## How to run

1. Clone the repo and create a virtual environment: `uv venv --python 3.13`
2. Install the dependency: `uv pip install boto3`
3. Configure AWS credentials for a read-only IAM user (the `AmazonS3ReadOnlyAccess` policy is enough): `aws configure`
4. Run the audit: `.venv\Scripts\python list_buckets.py`

## Example output

```
my-test-bucket - OK: public access fully blocked
my-test-bucket - WARNING: versioning not enabled

1 buckets checked, 1 warnings
```
## Run with Docker

1. Build the image: `docker build -t s3-auditor .`
2. Run it, sharing your AWS credentials read-only: `docker run --rm -v "$env:USERPROFILE\.aws:/root/.aws:ro" s3-auditor`

Credentials are mounted at run time and are never stored in the image.

## Built with

Python, boto3, AWS S3
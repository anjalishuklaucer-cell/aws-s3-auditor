import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

def check_public_access(name):
    try:
        config = s3.get_public_access_block(Bucket=name)
        settings = config["PublicAccessBlockConfiguration"]
        if all(settings.values()):
            return "OK: public access fully blocked"
        return "WARNING: public access not fully blocked"
    except ClientError as error:
        code = error.response["Error"]["Code"]
        if code == "NoSuchPublicAccessBlockConfiguration":
            return "WARNING: no public access block set"
        return "could not check: " + code

def check_versioning(name):
    versioning = s3.get_bucket_versioning(Bucket=name)
    if versioning.get("Status")== "Enabled":
        return "OK: versioning enabled"
    return "WARNING: versioning not enabled"

response = s3.list_buckets()
buckets = response["Buckets"]
warnings = 0

for bucket in buckets:
    name = bucket["Name"]
    results = [check_public_access(name), check_versioning(name)]
    for result in results:
        print(name, "-", result)
        if result.startswith("WARNING"):
            warnings = warnings + 1

print()
print(len(buckets), "buckets checked,", warnings, "warnings")
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")
response = s3.list_buckets()

for bucket in response["Buckets"]:
    name = bucket["Name"]
    try:
        config = s3.get_public_access_block(Bucket=name)
        settings = config["PublicAccessBlockConfiguration"]
        if all(settings.values()):
            print(name, "- OK: public access fully blocked")
        else:
            print(name, "- WARNING: public access not fully blocked")
    except ClientError as error:
        code = error.response["Error"]["Code"]
        if code == "NoSuchPublicAccessBlockConfiguration":
            print(name, "- WARNING: no public access block set")
        else:
            print(name, "- could not check:", code)

versioning = s3.get_bucket_versioning(Bucket=name)
status = versioning.get("Status")
if status == "Enabled":
    print(name, "- OK: versioning enabled")
else:
    print(name, "- WARNING: versioning not enabled")
import boto3
from moto import mock_aws


@mock_aws
def audit_s3_and_iam():
    s3 = boto3.client("s3", region_name="us-east-1")
    iam = boto3.client("iam")

    # 1. Create two simulated S3 buckets (one locked down, one exposed)
    s3.create_bucket(Bucket="prod-secure-logs-bucket")
    s3.put_public_access_block(
        Bucket="prod-secure-logs-bucket",
        PublicAccessBlockConfiguration={
            "BlockPublicAcls": True,
            "IgnorePublicAcls": True,
            "BlockPublicPolicy": True,
            "RestrictPublicBuckets": True,
        },
    )
    s3.create_bucket(Bucket="legacy-unprotected-bucket")

    # 2. Audit all S3 buckets for Public Access Block compliance
    print("--- S3 Public Access Audit ---")
    for bucket in s3.list_buckets()["Buckets"]:
        name = bucket["Name"]
        try:
            config = s3.get_public_access_block(Bucket=name)["PublicAccessBlockConfiguration"]
            if all(config.values()):
                print(f"[OK] {name}: Public access fully blocked")
            else:
                print(f"[WARNING] {name}: Partial public access block")
        except Exception:
            print(f"[ALERT] {name}: No Public Access Block configured!")

    # 3. Create simulated IAM users and audit MFA status
    iam.create_user(UserName="devops-admin")
    iam.create_user(UserName="ci-deploy-bot")

    print("\n--- IAM MFA Compliance Audit ---")
    for user in iam.list_users()["Users"]:
        username = user["UserName"]
        mfa_devices = iam.list_mfa_devices(UserName=username)["MFADevices"]
        if mfa_devices:
            print(f"[OK] {username}: MFA enabled")
        else:
            print(f"[ALERT] {username}: No MFA device attached!")


if __name__ == "__main__":
    audit_s3_and_iam()

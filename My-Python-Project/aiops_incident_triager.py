import json
import os
import boto3

def analyze_incident_with_bedrock(incident_log: str, use_live_aws: bool = False) -> dict:
    """
    AIOps Incident Triager: Uses boto3 + Amazon Bedrock (Claude 3 Haiku)
    to diagnose cloud/Kubernetes alerts and generate remediation runbooks.
    """
    prompt = (
        "You are a Senior DevOps & AWS Cloud Security Engineer. "
        "Analyze this infrastructure alert, identify the root cause, and provide "
        "exact CLI/Terraform remediation steps:\n\n"
        f"{incident_log}"
    )

    if not use_live_aws:
        # Simulated Amazon Bedrock response ($0.00 cost for local testing & CI)
        return {
            "engine": "Amazon Bedrock (Simulated Local Mode)",
            "severity": "HIGH",
            "root_cause": "S3 bucket 'legacy-unprotected-bucket' lacks Public Access Block configuration, exposing objects to potential public ACL/policy reads.",
            "remediation_cli": (
                "aws s3api put-public-access-block --bucket legacy-unprotected-bucket "
                "--public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,"
                "BlockPublicPolicy=true,RestrictPublicBuckets=true"
            ),
        }

    # Live Amazon Bedrock invocation via boto3
    bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")
    payload = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 400,
        "messages": [{"role": "user", "content": prompt}],
    }
    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        body=json.dumps(payload),
    )
    result = json.loads(response["body"].read())
    return {
        "engine": "Amazon Bedrock (Live)",
        "ai_analysis": result["content"][0]["text"],
    }

if __name__ == "__main__":
    sample_alert = "[ALERT] legacy-unprotected-bucket: No Public Access Block configured!"
    live_mode = os.getenv("USE_LIVE_BEDROCK", "false").lower() == "true"
    report = analyze_incident_with_bedrock(sample_alert, use_live_aws=live_mode)
    print(json.dumps(report, indent=2))

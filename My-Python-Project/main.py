import requests
import openpyxl

# 1. Fetch live repository data from GitHub API
host = "api." + "github.com"
response = requests.get(f"https://{host}/users/math-ade/repos")
repos = response.json()

# 2. Create a new Excel workbook and set up headers
workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "GitHub Portfolio"
sheet.append(["Repository Name", "Primary Language", "Description", "URL"])

# 3. Loop through each repo and write a row into Excel
for repo in repos:
    name = repo["name"]
    language = repo["language"] or "Infrastructure / Config"
    description = repo["description"] or "No description provided"
    url = repo["html_url"]

    sheet.append([name, language, description, url])

# 4. Save the spreadsheet
workbook.save("github_portfolio.xlsx")
print(f"Exported {len(repos)} repositories to github_portfolio.xlsx!")

import requests
import openpyxl

host = "api." + "github.com"
response = requests.get(f"https://{host}/users/math-ade/repos")
repos = response.json()

workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "GitHub Portfolio"
sheet.append(["Repository Name", "Primary Language", "Description", "URL"])

for repo in repos:
    name = repo["name"]
    language = repo["language"] or "Infrastructure / Config"
    description = repo["description"] or "No description provided"
    url = repo["html_url"]

    sheet.append([name, language, description, url])

workbook.save("github_portfolio.xlsx")
print(f"Exported {len(repos)} repositories to github_portfolio.xlsx!")
import boto3
from moto import mock_aws

@mock_aws
def run_aws_audit():
    # 1. Connect to simulated AWS EC2
    ec2 = boto3.client("ec2", region_name="us-east-1")

    # 2. Spin up 2 simulated servers
    instances = ec2.run_instances(
        ImageId="ami-12345678",
        MinCount=2,
        MaxCount=2,
        InstanceType="t3.micro"
    )["Instances"]

    # Stop the second server so we have one running and one stopped
    stopped_id = instances[1]["InstanceId"]
    ec2.stop_instances(InstanceIds=[stopped_id])

    # 3. Audit the simulated AWS account (just like real production)
    response = ec2.describe_instances()
    for reservation in response["Reservations"]:
        for inst in reservation["Instances"]:
            print(f"Instance: {inst['InstanceId']} | Type: {inst['InstanceType']} | State: {inst['State']['Name']}")

run_aws_audit()

import boto3, os, traceback
K=os.environ["AK"]; S=os.environ["SK"]
rt = boto3.client("bedrock-runtime", region_name="us-east-2", aws_access_key_id=K, aws_secret_access_key=S)
try:
    rt.converse(modelId="anthropic.claude-sonnet-5", messages=[{"role":"user","content":[{"text":"Reply with exactly: PONG"}]}], inferenceConfig={"maxTokens":16})
except Exception as e:
    print("FULLERR:", str(e))
b = boto3.client("bedrock", region_name="us-east-2", aws_access_key_id=K, aws_secret_access_key=S)
try:
    b.list_foundation_models()
except Exception as e:
    print("FULLERR2:", str(e))

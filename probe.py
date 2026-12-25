import boto3, json, os
K=os.environ["AK"]; S=os.environ["SK"]
cands = [
 "claude-sonnet-5","claude-opus-5-5","claude-opus-4-8","claude-sonnet-5-5","claude-haiku-4-5-20251001",
 "anthropic.claude-sonnet-4-5-20250929-v1:0",
 "us.anthropic.claude-sonnet-4-5-20250929-v1:0",
 "global.anthropic.claude-sonnet-4-5-20250929-v1:0",
 "anthropic.claude-opus-4-1-20250805-v1:0",
 "us.anthropic.claude-opus-4-1-20250805-v1:0",
 "anthropic.claude-haiku-4-5-20251001-v1:0",
 "us.anthropic.claude-haiku-4-5-20251001-v1:0",
 "anthropic.claude-sonnet-4-20250514-v1:0",
 "anthropic.claude-opus-4-20250514-v1:0",
 "anthropic.claude-3-5-sonnet-20241022-v2:0",
 "anthropic.claude-3-7-sonnet-20250219-v1:0",
 "anthropic.claude-3-5-haiku-20241022-v1:0",
 "anthropic.claude-sonnet-5-20260501-v1:0",
 "anthropic.claude-sonnet-5",
 "anthropic.claude-opus-5-5",
 "anthropic.claude-opus-4-8",
 "anthropic.claude-fable-5-2",
 "anthropic.claude-sonnet-5-5",
]
for r in ["us-east-2","us-east-1","us-west-2"]:
    rt = boto3.client("bedrock-runtime", region_name=r, aws_access_key_id=K, aws_secret_access_key=S)
    for mid in cands:
        try:
            resp = rt.converse(modelId=mid, messages=[{"role":"user","content":[{"text":"Reply with exactly: PONG"}]}], inferenceConfig={"maxTokens":16})
            print("PONG?", r, mid, json.dumps(resp["output"])[:300])
        except Exception as e:
            print("ERR", r, mid, str(e)[:180])

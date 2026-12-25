import boto3, json, os
K=os.environ["AK"]; S=os.environ["SK"]
for r in ["us-east-2","us-east-1","us-west-2"]:
    try:
        c = boto3.client("bedrock", region_name=r, aws_access_key_id=K, aws_secret_access_key=S)
        ms = c.list_foundation_models()["modelSummaries"]
        ids = sorted(set(m["modelId"] for m in ms))
        print("REGION", r, "models", len(ids))
        cl = [i for i in ids if "claude" in i.lower()]
        print("claude ids", cl[:80])
        if not cl: continue
        rt = boto3.client("bedrock-runtime", region_name=r, aws_access_key_id=K, aws_secret_access_key=S)
        for mid in cl:
            try:
                resp = rt.converse(modelId=mid, messages=[{"role":"user","content":[{"text":"Reply with exactly: PONG"}]}], inferenceConfig={"maxTokens":16})
                print("PONG?", r, mid, json.dumps(resp["output"])[:300])
            except Exception as e:
                print("ERR", r, mid, str(e)[:160])
    except Exception as e:
        print("REGIONERR", r, str(e)[:200])

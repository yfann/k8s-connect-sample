from kubernetes import client, config
# 如果在集群外，可以直接加载本地 kubeconfig
# config.load_kube_config()
# 如果在 Pod 内，可以用：
# config.load_incluster_config()
# 手动配置（用 token 方式）

token="eyJhbGciOiJSUzI1NiIsImtpZCI6IjZyU2RCSXpFczZ0ZkdxbmhuRW9aSFF5bnVCREozSHBtVjNaUjVYZHFlOUkifQ.eyJhdWQiOlsiaHR0cHM6Ly9rdWJlcm5ldGVzLmRlZmF1bHQuc3ZjLmNsdXN0ZXIubG9jYWwiXSwiZXhwIjoxNzU3NDkzOTcyLCJpYXQiOjE3NTc0OTAzNzIsImlzcyI6Imh0dHBzOi8va3ViZXJuZXRlcy5kZWZhdWx0LnN2Yy5jbHVzdGVyLmxvY2FsIiwianRpIjoiNTE4MjZlNjYtMDQxZi00ZTI2LTkzOGUtNGNiMGQ4NzJhZDlmIiwia3ViZXJuZXRlcy5pbyI6eyJuYW1lc3BhY2UiOiJrdWJlLXN5c3RlbSIsInNlcnZpY2VhY2NvdW50Ijp7Im5hbWUiOiJteS1hZG1pbiIsInVpZCI6IjdmMzdmZmRkLWJiMzMtNDc0Yi05ZDY0LTEwMmU2ZjgxNmVjNSJ9fSwibmJmIjoxNzU3NDkwMzcyLCJzdWIiOiJzeXN0ZW06c2VydmljZWFjY291bnQ6a3ViZS1zeXN0ZW06bXktYWRtaW4ifQ.W4kp_APS23vlUgcbpD13SWWN35v6D6ImCrw5PNcP5V3n_OPLeyPLqD79PFvefsAe_Jo8H88ANARIe8qPy-EthoSXx8BjFodZk46B6fq6aUVbbpu_arEqGI31yfh7exRecisll11RFZZx382DIF_gZk_hBQhHL7hpa3ljgImAPMBmBxgtsNb2GAezG-cY9h3hZ6jQ7iir-6n8GsgSjKbcnBd3szg67WV9lcHFfjtdWhGKEX8siSo1Ewur9vXeinI6UNZuSfuxoD92484lIESI3PuY05oUhQhen2WSmRTfzP1GMmPuk2If-94b8RFa16nOP3yncwXKLWRcnc_Sb4Hl_g"

try:
    # ----------------------------
    # 3. 初始化 CoreV1Api
    # ----------------------------
    print("Creating API client")
    configuration = client.Configuration()
    configuration.host = "https://kubernetes.docker.internal:6443"
    
    # CA证书配置方式有三种：
    # 1. 使用系统默认CA证书（推荐，安全）
    configuration.verify_ssl = True
    
    # 2. 关闭SSL验证（不推荐，不安全，仅用于测试）
    # configuration.verify_ssl = False
    
    # 3. 指定自定义CA证书文件（推荐，用于自签名证书）
    # 获取kubeconfig中的CA证书路径
    import os
    # Windows路径格式
    ca_cert_path = os.path.join(os.environ["USERPROFILE"], ".kube", "ca.crt")  # Windows路径
    configuration.ssl_ca_cert = ca_cert_path
    configuration.tls_server_name ="kubernetes.docker.internal"
    # 用 api_key 方式封装 token
    configuration.api_key = {"authorization": "Bearer " + token}
    # 生成 API 客户端
    api_client = client.ApiClient(configuration)
    # 调用核心 API
    api = client.CoreV1Api(api_client)
    
    # ----------------------------
    # 4. 获取所有命名空间
    # ----------------------------
    print("Retrieving all namespaces")
    namespaces = api.list_namespace()
    
    # ----------------------------
    # 5. 显示命名空间信息
    # ----------------------------
    print("\n所有命名空间列表:")
    print("=" * 60)
    print(f"{'名称':<30} {'状态':<15} {'创建时间'}")
    print("-" * 60)
    
    for ns in namespaces.items:
        name = ns.metadata.name
        status = ns.status.phase if ns.status and ns.status.phase else "Unknown"
        creation_time = ns.metadata.creation_timestamp if ns.metadata.creation_timestamp else "Unknown"
        print(f"{name:<30} {status:<15} {creation_time}")
    
    print("=" * 60)
    print(f"总计: {len(namespaces.items)} 个命名空间")
    
except Exception as ex:
    print("❌ 获取命名空间时出错:", ex)
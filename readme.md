

## create token in k8s
+ kubectl create sa my-admin -n kube-system
+ kubectl create clusterrolebinding my-admin-binding  --clusterrole=cluster-admin  --serviceaccount=kube-system:my-admin
+ kubectl -n kube-system create token my-admin


## craete crt from kube config
+ kubectl config view --raw -o jsonpath='{.clusters[0].cluster.certificate-authority-data}' > C:\Users\<username>\.kube\ca.b64
+ certutil -decode C:\Users\<username>\.kube\ca.b64 C:\Users\<username>\.kube\ca.crt





## tips

+ port_number
    + 如果k8s service中用了命名端口`name: http`，在调k8s服务访问proxy后的path时必须传port_number
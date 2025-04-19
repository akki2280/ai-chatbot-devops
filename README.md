[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/W2D4ATlU)
# CSE427

Duy Huynh 520644 joshhn
Mijung Jung 509822 mijung2024

## Project Architecture
[User]
   |
[Frontend (optional)] → [FastAPI Server]
                          |
                 [Haystack Pipeline]
                  /             \
      [Document Store]     [Retriever + Reader (LLM)]

### Local usage
To build a docker image for the app, run:
```
docker build -t edu-chatbot .
```

To run the image:
```
docker run -p 8000:8000 edu-chatbot
```

To upload document to train the chat bot:
```
curl -X POST "http://127.0.0.1:8000/upload/" -H "accept: application/json" -H "Content-Type: multipart/form-data" -F "file=@<Insert location to document>"
```

Example:
```
curl -X POST "http://127.0.0.1:8000/upload/" -H "accept: application/json" -H "Content-Type: multipart/form-data" -F "file=@sample_docs/cloud_computing_notes.txt"
```

To send question to chatbot:
```
curl "http://127.0.0.1:8000/query/?question=<Insert question here>"
```

Example:
```
curl "http://127.0.0.1:8000/query/?question=What%20is%20SaaS%3F"
```

### Using Prometheus + Grafana
Create helm chart
```
helm create edu-chatbot
helm install -f values.yaml edu-chatbot .

```

Install Prometheus + Grafana with Helm:
```
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install monitoring prometheus-community/kube-prometheus-stack
```

Access Grafana:
```
kubectl port-forward svc/monitoring-grafana 3000:80
```

### Using Terraform
Install terraform on Mac (local):
```
brew install terraform
```

Run Terraform:
```
cd terraform/
terraform init
terraform apply
```
Terraform will:
- Set up a VPC with subnets and NAT
- Create an EKS cluster
- Launch nodes and output the kubeconfig to use with kubectl

```
aws eks --region us-east-1 update-kubeconfig --name edu-chatbot-cluster
kubectl get nodes
```





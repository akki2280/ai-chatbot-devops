[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/W2D4ATlU)
# CSE427

Duy Huynh 520644 joshhn
Mijung Jung 509822 mijung2024

helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

helm install monitoring prometheus-community/kube-prometheus-stack


Project Architecture
[User]
   |
[Frontend (optional)] → [FastAPI Server]
                          |
                 [Haystack Pipeline]
                  /             \
      [Document Store]     [Retriever + Reader (LLM)]

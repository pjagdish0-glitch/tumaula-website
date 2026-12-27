#!/bin/bash
set -e

TAG=${1:-$(date +%s)}
IMAGE="tumaula-website:$TAG"

echo "1/4 Transferring files to devops-node-1..."
multipass exec devops-node-1 -- rm -rf /home/ubuntu/tumaula-website
multipass exec devops-node-1 -- mkdir -p /home/ubuntu/tumaula-website
multipass transfer -r Dockerfile *.html style.css manifest.json sw.js images devops-node-1:/home/ubuntu/tumaula-website/

echo "2/4 Building $IMAGE on devops-node-1..."
multipass exec devops-node-1 -- bash -c "cd ~/tumaula-website && docker build -t $IMAGE . && docker save $IMAGE -o web.tar && sudo k3s ctr -n k8s.io images import web.tar"

echo "3/4 Importing $IMAGE onto devops-node-2 and devops-node-3..."
multipass transfer devops-node-1:/home/ubuntu/tumaula-website/web.tar /tmp/web.tar
for node in devops-node-2 devops-node-3; do
  multipass transfer /tmp/web.tar $node:/tmp/web.tar
  multipass exec $node -- sudo k3s ctr -n k8s.io images import /tmp/web.tar
  multipass exec $node -- rm -f /tmp/web.tar
done
rm -f /tmp/web.tar

echo "4/4 Rolling out $IMAGE to Kubernetes..."
kubectl set image deployment/devops-web nginx=$IMAGE
kubectl rollout status deployment devops-web
echo "Done! Refresh http://devops-node-1"

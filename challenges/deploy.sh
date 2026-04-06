#!/bin/sh

for chal in $(find . -name "challenge.yaml"); do
	pushd $(dirname $chal)
	
	kctf chal start &
	
	popd
done

wait

pushd ingress-nginx

helm upgrade --install ingress-nginx ingress-nginx --repo https://kubernetes.github.io/ingress-nginx --namespace ingress-nginx --create-namespace --values values.yaml
kubectl apply -f http.yaml

popd


#!/usr/bin/env python3
from aws_cdk import (
    App,
    CfnOutput,
    Stack,
    aws_ec2 as ec2,
    aws_ecs as ecs,
    aws_ecs_patterns as ecs_patterns,
)
from constructs import Construct


class Ice4Stack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # 1) VPC with max 2 AZs
        vpc = ec2.Vpc(
            self,
            "ice4Vpc",
            max_azs=2,
            vpc_name="ice4Vpc",
        )

        # 2) ECS Cluster in that VPC
        cluster = ecs.Cluster(
            self,
            "ice4Cluster",
            vpc=vpc,
            cluster_name="ice4Cluster",
        )

        # 3) Fargate service with Network Load Balancer
        fargate_service = ecs_patterns.NetworkLoadBalancedFargateService(
            self,
            "ice4Service",
            cluster=cluster,
            task_image_options=ecs_patterns.NetworkLoadBalancedTaskImageOptions(
                image=ecs.ContainerImage.from_registry("amazon/amazon-ecs-sample"),
            ),
            public_load_balancer=True,
        )

        # 4) Allow HTTP (80) from anywhere
        service_sg = fargate_service.service.connections.security_groups[0]
        service_sg.add_ingress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(80),
            description="Allow HTTP access from anywhere",
        )

        # 5) Output the Load Balancer DNS name
        CfnOutput(
            self,
            "LoadBalancerDNS",
            value=fargate_service.load_balancer.load_balancer_dns_name,
            description="Network Load Balancer DNS for the ice4Service",
        )


app = App()
Ice4Stack(app, "Ice4Stack")
app.synth()

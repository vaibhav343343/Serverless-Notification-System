# 🚀 Serverless EC2 State Notification System

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-Serverless-orange.svg)](https://aws.amazon.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An automated, serverless event-driven architecture that listens to AWS EC2 instance state changes and pushes real-time alerts via Amazon SNS. 

This project significantly **reduces incident response time from 10+ minutes to under 30 seconds**, ensuring high availability and rapid response to infrastructure changes.

## 🌟 Architecture & Workflow
1. **EC2 State Change**: An EC2 instance changes state (e.g., `pending`, `running`, `stopping`, `stopped`, `terminated`).
2. **Amazon EventBridge**: Captures the state change event automatically.
3. **AWS Lambda**: EventBridge triggers a Python-based Lambda function, passing the event payload.
4. **Amazon SNS**: The Lambda function parses the event and publishes a formatted message to an SNS topic.
5. **Real-time Alerting**: Subscribers (Email, SMS, PagerDuty, Slack, etc.) receive the alert instantly.

## 🛠️ Technology Stack
- **Language**: Python (boto3)
- **Compute**: AWS Lambda
- **Event Bus**: Amazon EventBridge
- **Messaging**: Amazon SNS (Simple Notification Service)
- **Monitoring**: Amazon CloudWatch

## 📋 Prerequisites
- AWS Account with appropriate permissions.
- AWS CLI configured locally.
- Target email/phone number subscribed to an AWS SNS Topic.

## 🚀 Setup & Deployment Guide

### 1. Create an SNS Topic
1. Go to the AWS Management Console -> **SNS**.
2. Create a new **Standard Topic** (e.g., `EC2-Alerts-Topic`).
3. Create a **Subscription** for this topic (Email or SMS) and confirm the subscription via your email/phone.
4. Note down the **Topic ARN**.

### 2. Deploy the Lambda Function
1. Go to AWS Management Console -> **Lambda**.
2. Create a new function:
   - **Runtime**: Python 3.9+
   - **Architecture**: x86_64 or arm64
3. Add the code from `src/ec2_state_notifier.py` into the Lambda code editor.
4. Under **Configuration -> Environment variables**, add:
   - Key: `SNS_TOPIC_ARN`
   - Value: `arn:aws:sns:REGION:ACCOUNT_ID:EC2-Alerts-Topic` (Your topic ARN)
5. Under **Configuration -> Permissions**, ensure the Execution Role has policies for:
   - `AWSLambdaBasicExecutionRole` (for CloudWatch Logs)
   - `sns:Publish` access to your SNS Topic.

### 3. Configure EventBridge Rule
1. Go to AWS Management Console -> **Amazon EventBridge**.
2. Create a new Rule:
   - **Rule type**: Rule with an event pattern.
   - **Event source**: AWS events or EventBridge partner events.
   - **Creation method**: Custom pattern.
   - **Event Pattern**:
     ```json
     {
       "source": ["aws.ec2"],
       "detail-type": ["EC2 Instance State-change Notification"]
     }
     ```
3. Set the **Target** to the **AWS Lambda function** you created in Step 2.

## 📂 Project Structure
```text
.
├── src/
│   └── ec2_state_notifier.py    # Python Lambda function logic
├── requirements.txt             # Python dependencies (boto3)
└── README.md                    # Project documentation
```

## 👨‍💻 Author

**Vaibhav Sudrik**
- **Email**: [vaibhavsudrik2005@gmail.com](mailto:vaibhavsudrik2005@gmail.com)
- **GitHub**: [@vaibhav343343](https://github.com/vaibhav343343)

## 📄 License
This project is licensed under the [MIT License](LICENSE).

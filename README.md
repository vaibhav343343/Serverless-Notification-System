# Serverless Notification System

A highly scalable, cloud-native Serverless Notification System built using Node.js and the Serverless Framework. This project is designed to easily integrate with AWS services like Amazon SNS (Simple Notification Service) and Amazon SES (Simple Email Service) to send SMS and Email notifications via a REST API.

## Features
- **Serverless Architecture**: Built on AWS Lambda for cost-efficiency and auto-scaling.
- **Multi-channel Support**: Capable of sending SMS and Emails.
- **REST API**: Exposes an HTTP endpoint to trigger notifications.
- **Local Development**: Configured with `serverless-offline` for easy local testing.

## Tech Stack
- Node.js
- AWS Lambda
- Amazon API Gateway
- Amazon SNS & SES
- Serverless Framework

## Prerequisites
- Node.js (v18.x or higher)
- AWS CLI configured with appropriate credentials
- Serverless Framework globally installed (`npm install -g serverless`)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/vaibhav343343/Serverless-Notification-System.git
   cd Serverless-Notification-System
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

## Running Locally

You can test the API locally using the `serverless-offline` plugin.

```bash
npm start
```

The API will be available at: `http://localhost:3000/dev/notify`

### Testing the API Locally

You can use `curl` or Postman to test the endpoint:

**Send an Email Mock:**
```bash
curl -X POST http://localhost:3000/dev/notify \
  -H 'Content-Type: application/json' \
  -d '{
    "type": "email",
    "recipient": "test@example.com",
    "message": "Hello from Serverless!"
  }'
```

**Send an SMS Mock:**
```bash
curl -X POST http://localhost:3000/dev/notify \
  -H 'Content-Type: application/json' \
  -d '{
    "type": "sms",
    "recipient": "+1234567890",
    "message": "Your OTP code is 1234"
  }'
```

## Deployment

To deploy the project to AWS, simply run:

```bash
npm run deploy
```

This will output the live API endpoint provided by AWS API Gateway.

## Project Structure
```text
.
├── src/
│   └── handler.js       # AWS Lambda function logic
├── serverless.yml       # Serverless infrastructure configuration
├── package.json         # Project dependencies and scripts
└── README.md            # Project documentation
```

## License
MIT

import json
import os
import logging
import boto3

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize SNS client
sns_client = boto3.client('sns')

# Environment variable for SNS Topic ARN
SNS_TOPIC_ARN = os.environ.get('SNS_TOPIC_ARN')

def lambda_handler(event, context):
    """
    AWS Lambda function to handle EC2 state-change events from EventBridge
    and send notifications via SNS.
    """
    logger.info(f"Received event: {json.dumps(event)}")
    
    try:
        # Extract EC2 instance ID and state from the EventBridge event
        detail = event.get('detail', {})
        instance_id = detail.get('instance-id', 'Unknown Instance')
        state = detail.get('state', 'Unknown State')
        
        # Format the notification message
        subject = f"EC2 Instance State Change Alert: {state.upper()}"
        message = (
            f"EC2 Instance State Change Detected!\n\n"
            f"Instance ID: {instance_id}\n"
            f"New State: {state}\n"
            f"Time: {event.get('time')}\n"
            f"Region: {event.get('region')}\n\n"
            f"Please check the AWS Console for more details."
        )
        
        logger.info(f"Publishing message to SNS Topic: {SNS_TOPIC_ARN}")
        
        # Publish message to SNS
        response = sns_client.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject=subject[:100],  # Subject max length is 100 characters
            Message=message
        )
        
        logger.info(f"Message published successfully. MessageId: {response['MessageId']}")
        
        return {
            'statusCode': 200,
            'body': json.dumps('Notification sent successfully!')
        }
        
    except Exception as e:
        logger.error(f"Error processing event or sending notification: {str(e)}")
        raise e

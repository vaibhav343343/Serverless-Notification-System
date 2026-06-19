'use strict';

const AWS = require('aws-sdk');

// Mock SNS or SES notification
module.exports.sendNotification = async (event) => {
  try {
    const body = JSON.parse(event.body);
    const { type, message, recipient } = body;

    if (!type || !message || !recipient) {
      return {
        statusCode: 400,
        body: JSON.stringify({ error: 'Missing required fields: type, message, recipient' }),
      };
    }

    // Example logic for SNS (SMS)
    if (type === 'sms') {
      const sns = new AWS.SNS();
      const params = {
        Message: message,
        PhoneNumber: recipient,
      };
      // Uncomment to actually send:
      // await sns.publish(params).promise();
      
      console.log(`Simulated sending SMS to ${recipient}: ${message}`);
    } 
    // Example logic for SES (Email)
    else if (type === 'email') {
      const ses = new AWS.SES();
      const params = {
        Destination: { ToAddresses: [recipient] },
        Message: {
          Body: { Text: { Data: message } },
          Subject: { Data: 'New Notification' }
        },
        Source: 'noreply@yourdomain.com'
      };
      // Uncomment to actually send:
      // await ses.sendEmail(params).promise();
      
      console.log(`Simulated sending Email to ${recipient}: ${message}`);
    } else {
       return {
        statusCode: 400,
        body: JSON.stringify({ error: 'Invalid notification type. Use "sms" or "email"' }),
      };
    }

    return {
      statusCode: 200,
      body: JSON.stringify({
        message: 'Notification sent successfully!',
        data: { type, recipient }
      }),
    };
  } catch (error) {
    console.error('Error sending notification:', error);
    return {
      statusCode: 500,
      body: JSON.stringify({ error: 'Internal Server Error' }),
    };
  }
};

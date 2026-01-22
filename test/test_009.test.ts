import * as cdk from 'aws-cdk-lib/core';
import { Template, Match } from 'aws-cdk-lib/assertions';
import * as Test009 from '../lib/test_009-stack';

test('SQS Queue and SNS Topic Created', () => {
  const app = new cdk.App();
  // WHEN
  const stack = new Test009.Test009Stack(app, 'MyTestStack');
  // THEN

  const template = Template.fromStack(stack);

  // TODO
});

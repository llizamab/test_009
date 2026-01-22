import { Stack, StackProps } from 'aws-cdk-lib/core';
import { Function, Runtime, Code, Alias } from 'aws-cdk-lib/aws-lambda';
import { LogGroup, RetentionDays } from 'aws-cdk-lib/aws-logs';
import { RemovalPolicy, Duration } from 'aws-cdk-lib';
import { RestApi, LambdaIntegration } from 'aws-cdk-lib/aws-apigateway';
import { Construct } from 'constructs';

export class Test009Stack extends Stack {
  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope, id, props);

    const functionName = 'ReportGenerator';

    const customLogGroup = new LogGroup(this, 'CustomLogGroup', {
      logGroupName: `/aws/lambda/${functionName}`,
      retention: RetentionDays.ONE_WEEK,
      removalPolicy: RemovalPolicy.DESTROY,
    });

    const myLambda = new Function(this, 'ReportGenerator', {
      runtime: Runtime.PYTHON_3_14,
      handler: 'report.handler',
      code: Code.fromAsset('lambda',
        {
          bundling: {
            image: Runtime.PYTHON_3_14.bundlingImage,
            command: [
              'bash', '-c',
              'pip install -r requirements.txt -t /asset-output && cp -au . /asset-output'
            ],
          },
        }
      ),
      functionName: functionName,
      memorySize: 128,
      timeout: Duration.seconds(35),
      logGroup: customLogGroup,
    });

    const version = myLambda.currentVersion;
    const liveAlias = new Alias(this, 'LambdaAlias', {
      aliasName: 'test',
      version,
      provisionedConcurrentExecutions: 1,
    });

    const api = new RestApi(this, 'ReportGeneratorApi', {
      restApiName: 'My ReportGenerator API',
      binaryMediaTypes: ['image/png', 'application/pdf', '*/*'],
      deployOptions: {
        stageName: 'v1', 
      },
    });

    const myResource = api.root.addResource('report');
    myResource.addMethod('GET',  new LambdaIntegration(liveAlias), {
      apiKeyRequired: true, 
    });

    const apiKey = api.addApiKey('ApiKey', {
      apiKeyName: 'MyServiceApiKey',
      description: 'API Key for accessing MyService',
    });

    const plan = api.addUsagePlan('UsagePlan', {
      name: 'BasicUsagePlan',
    });

    plan.addApiStage({
      stage: api.deploymentStage,
    });

    plan.addApiKey(apiKey);
  }
}

#!/usr/bin/env node
import * as cdk from 'aws-cdk-lib/core';
import { Test009Stack } from '../lib/test_009-stack';

const app = new cdk.App();
new Test009Stack(app, 'Test009Stack');

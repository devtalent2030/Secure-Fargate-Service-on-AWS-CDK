import aws_cdk as core
import aws_cdk.assertions as assertions

from ice4_123456789.ice4_123456789_stack import Ice4123456789Stack

# example tests. To run these tests, uncomment this file along with the example
# resource in ice4_123456789/ice4_123456789_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = Ice4123456789Stack(app, "ice4-123456789")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })

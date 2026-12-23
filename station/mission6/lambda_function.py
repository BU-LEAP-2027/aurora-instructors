from page import build_page


# AWS calls this function every time somebody opens your page
def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "text/html; charset=utf-8"},
        "body": build_page(),
    }

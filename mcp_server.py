
# import requests

# url = "http://localhost:5000/mcp/"

# headers = {
#     "Accept": "application/json,text/event-stream",
# }

# body = { 
#     "jsonrpc": "2.0",
#     "method": "tools/list",
#     "id":1,
#     "params":{},

# }
# response = requests.post(url, headers=headers,json=body, stream=True)
# print(response.text)        

# for line in response.iter_lines():
#     if line:
#         print(line)

import requests

def main():
    print("Hello from mcp-start!")

    url = "http://localhost:8000/mcp/"
    headers = {"Accept": "application/json,text/event-stream"}
    body = {
        "jsonrpc": "2.0",
        "method": "tools/list",
        "id": 1,
        "params": {},
    }

    try:
        response = requests.post(url, headers=headers, json=body, stream=True)
        print("Server response:", response.text)
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to MCP server. Make sure it's running on port 8000.")

if __name__ == "__main__":
    main()

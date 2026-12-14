from l6a import serve

serve([
    '{"jsonrpc":"2.0","id":3,"method":"tools/call",'
    '"params":{"name":"add","arguments":{"a":"2","b":3}}}',
    '{"jsonrpc":"2.0","id":4,"method":"tools/call",'
    '"params":{"name":"mul","arguments":{}}}',
    '{"jsonrpc":"2.0","id":5,"method":"ping2"}',
    '{"jsonrpc":"2.0","method":"notifications/cancelled",'
    '"params":{"requestId":9}}',
    '{"jsonrpc":"2.0","id":6,',
])
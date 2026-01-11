 # AWS Lambda vs EC2 – Local Knowledge for Referee Tool

## AWS Lambda (Serverless)
- Fully managed compute service.
- Automatically scales with requests.
- Pay only for execution time.
- Ideal for short tasks (under 15 minutes).
- Event-driven workloads supported.
- No server or infrastructure management.
- Cold starts may cause delay.
- Not ideal for long-running or CPU-heavy workloads.

## Amazon EC2 (Virtual Machines)
- Full control over OS, runtime, storage, networking.
- Runs continuously.
- You pay even when idle.
- Manual or auto scaling needed.
- Best for heavy compute, ML, streaming, gaming servers.
- More maintenance and setup time required.

## Key Comparisons

### Cost
- Lambda: Cheap for low traffic; expensive at massive scale.
- EC2: Expensive when idle; cheaper for predictable usage.

### Performance
- Lambda: Cold starts → slight delay sometimes.
- EC2: Consistent and stable performance.

### Deployment
- Lambda: Deploy in seconds.
- EC2: Takes minutes; must set up instance.

### Scalability
- Lambda: Auto-scaling built-in.
- EC2: Scaling groups required.

### Best Use Cases
**Lambda:** APIs, event-driven apps, CRON jobs, background tasks.  
**EC2:** ML workloads, streaming apps, gaming servers, databases.

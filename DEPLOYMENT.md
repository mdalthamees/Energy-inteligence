# Deployment Notes

## Recommended: local execution
Use the README setup commands. This is the most reliable supported mode because files remain on the local filesystem.

## Public hosting considerations
- Never expose Flask's development server or `debug=True` publicly.
- Set a strong `SECRET_KEY` using the host's environment configuration.
- Use a production WSGI server such as Gunicorn where supported.
- Free hosting may sleep, restart, restrict memory/CPU, or provide ephemeral storage. Uploaded files and model state can disappear on restart.
- Long forecasting jobs may exceed free-tier request timeouts.
- This app intentionally has no database. Multi-user persistence and access isolation are not provided.
- Check each host's current terms and filesystem behavior before deploying. Do not promise durable uploads on serverless platforms.

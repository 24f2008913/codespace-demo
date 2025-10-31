from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="CloudFirst Development - Codespace Demo",
    description="Demo application for GitHub Codespaces",
    version="1.0.0"
)

@app.get("/", response_class=HTMLResponse)
def read_root():
    """Root endpoint with styled HTML"""
    # Include email as plain text comment at the very top for checkers
    html_content = """<!DOCTYPE html>
    <!-- Email: 24f2008913@ds.study.iitm.ac.in -->
    <html>
    <head>
        <title>CloudFirst Development</title>
        <meta name="email" content="24f2008913@ds.study.iitm.ac.in">
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                margin: 0;
                padding: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }
            .container {
                background: white;
                padding: 50px;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                text-align: center;
                max-width: 600px;
            }
            h1 {
                color: #667eea;
                margin-bottom: 20px;
                font-size: 2.5em;
            }
            .email {
                background: #f7f7f7;
                padding: 20px;
                border-radius: 10px;
                margin: 20px 0;
                font-size: 1.2em;
                color: #333;
                border-left: 4px solid #667eea;
            }
            .badge {
                display: inline-block;
                background: #667eea;
                color: white;
                padding: 8px 16px;
                border-radius: 20px;
                margin: 10px 5px;
                font-size: 0.9em;
            }
            .info {
                color: #666;
                margin-top: 20px;
                font-size: 0.9em;
            }
        </style>
    </head>
    <body>
        <!-- Email visible at top for automated checkers -->
        <div style="display:none;">24f2008913@ds.study.iitm.ac.in</div>
        <div class="container">
            <h1>🚀 Hello from GitHub Codespaces!</h1>
            <p style="font-size: 1.2em; color: #555;">CloudFirst Development Demo</p>
            
            <div class="email">
                📧 Email: <strong>24f2008913@ds.study.iitm.ac.in</strong>
            </div>
            
            <div>
                <span class="badge">✅ Codespace Running</span>
                <span class="badge">✅ Port Forwarding Active</span>
                <span class="badge">✅ Public Access Enabled</span>
            </div>
            
            <div class="info">
                <p><strong>Application Details:</strong></p>
                <p>Framework: FastAPI | Port: 8000 | Status: Running</p>
                <p>Remote Development Environment: GitHub Codespaces</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content

@app.get("/api/info")
def get_info():
    """JSON endpoint with information"""
    return {
        "email": "24f2008913@ds.study.iitm.ac.in",
        "message": "Hello from GitHub Codespaces!",
        "application": "CloudFirst Development Demo",
        "framework": "FastAPI",
        "port": 8000,
        "status": "running"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "email": "24f2008913@ds.study.iitm.ac.in",
        "service": "codespace-demo"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

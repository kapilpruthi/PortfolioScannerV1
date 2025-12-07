# Portfolio Monitor Web Dashboard

Beautiful web interface for your stock portfolio monitoring system.

## Features

- 📊 **Real-time Portfolio Overview** - Total value, daily changes, P&L
- 📈 **Interactive Charts** - Allocation pie chart and performance bar chart
- ⚠️ **Risk Alerts** - Visual alerts for portfolio risks
- 📰 **Live News Feed** - Latest news with sentiment analysis
- 🔄 **Auto-refresh** - Updates every 5 minutes automatically
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile

## Quick Start

### Option 1: Using the startup script

```bash
./run_dashboard.sh
```

### Option 2: Manual start

```bash
# Install Flask
pip install flask

# Start the server
python web/app.py
```

### Option 3: From project root

```bash
cd web
python app.py
```

## Access the Dashboard

Once started, open your browser to:

**http://localhost:5000**

## API Endpoints

The dashboard also provides REST API endpoints:

- `GET /api/portfolio` - Complete portfolio data
- `GET /api/refresh` - Force refresh data
- `GET /api/holdings` - Just holdings data
- `GET /api/news` - Just news data

### Example API Usage

```bash
# Get portfolio data
curl http://localhost:5000/api/portfolio

# Force refresh
curl http://localhost:5000/api/refresh

# Get holdings only
curl http://localhost:5000/api/holdings
```

## Dashboard Sections

### 1. Overview Stats
- Total portfolio value
- Daily change percentage
- Unrealized P&L
- Number of holdings

### 2. Charts
- **Allocation Chart**: Doughnut chart showing portfolio distribution
- **Performance Chart**: Bar chart showing daily changes per stock

### 3. Risk Alerts
- Volatility spikes
- Concentration risks
- Trend reversals

### 4. Holdings Table
- Detailed view of each position
- Current prices and values
- P&L calculations
- Trend indicators

### 5. News Feed
- Latest news for your stocks
- Sentiment analysis (Bullish/Bearish/Neutral)
- Related tickers
- Confidence scores

## Configuration

### Change Port

Edit `web/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change port here
```

### Cache Duration

Data is cached for 5 minutes by default. To change:

Edit `web/app.py`:
```python
if age < 300:  # Change 300 to desired seconds
```

### Auto-refresh Interval

Edit `web/templates/dashboard.html`:
```javascript
setInterval(loadData, 5 * 60 * 1000);  // Change 5 to desired minutes
```

## Customization

### Colors

Edit the CSS in `web/templates/dashboard.html`:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Chart Colors

Edit the chart configuration:
```javascript
backgroundColor: [
    '#667eea', '#764ba2', '#f093fb', '#4facfe',
    // Add your colors here
]
```

## Troubleshooting

### Port Already in Use

```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or use a different port
python web/app.py --port 8080
```

### Flask Not Found

```bash
pip install flask
```

### Data Not Loading

1. Check if `portfolio.json` exists
2. Verify internet connection (for news)
3. Check console for errors (F12 in browser)

## Production Deployment

For production use, consider:

### Using Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web.app:app
```

### Using Docker

```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "web/app.py"]
```

### Environment Variables

```bash
export FLASK_ENV=production
export PORTFOLIO_FILE=/path/to/portfolio.json
python web/app.py
```

## Security Notes

- The dashboard runs on localhost by default
- For remote access, use a reverse proxy (nginx)
- Add authentication for production use
- Use HTTPS in production

## Screenshots

The dashboard includes:
- Modern gradient design
- Smooth animations
- Responsive layout
- Professional charts
- Clean typography

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: Vanilla JavaScript
- **Charts**: Chart.js
- **Styling**: Custom CSS with gradients
- **Icons**: Unicode emojis

## Performance

- Initial load: ~2-5 seconds (depends on portfolio size)
- Cached loads: Instant
- Auto-refresh: Every 5 minutes
- API response: < 1 second (cached)

## Future Enhancements

- [ ] Historical performance charts
- [ ] Portfolio comparison
- [ ] Export to PDF
- [ ] Email alerts
- [ ] Dark mode
- [ ] Mobile app
- [ ] Real-time WebSocket updates
- [ ] Multi-portfolio support

## Support

For issues or questions:
1. Check the main project README
2. Review the troubleshooting section
3. Check browser console for errors
4. Verify API endpoints work: `curl http://localhost:5000/api/portfolio`

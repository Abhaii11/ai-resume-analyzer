# 🔄 Retry Logic & Error Handling Guide

## Problem
The Gemini API occasionally returns **503 Service Unavailable** errors when the service is overloaded, causing the application to fail immediately.

## Solution
Implemented **automatic retry logic with exponential backoff** to handle temporary API failures gracefully.

## How It Works

### Retry Strategy

The application now automatically retries failed API calls with intelligent backoff:

```
Attempt 1: Immediate
Attempt 2: Wait 1 second, then retry
Attempt 3: Wait 2 seconds, then retry
Attempt 4: Wait 4 seconds, then retry
```

### Error Handling

| Error Code | Status | Action |
|-----------|--------|--------|
| **200** | ✅ Success | Return result immediately |
| **503** | ⏳ Overloaded | Retry with exponential backoff (1, 2, 4 sec) |
| **429** | ⏳ Rate Limited | Retry with longer backoff (5, 10, 15 sec) |
| **Timeout** | ⏳ Slow Response | Retry with exponential backoff |
| **Other** | ❌ Error | Return error message |

## Implementation Details

### Updated Function: `call_gemini_api()`

```python
def call_gemini_api(prompt, max_retries=3):
    """Call Gemini API with retry logic"""
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, timeout=30)
            
            if response.status_code == 200:
                return result  # Success!
            
            elif response.status_code == 503:
                # Retry with exponential backoff
                wait_time = 2 ** attempt  # 1, 2, 4 seconds
                time.sleep(wait_time)
                continue
            
            elif response.status_code == 429:
                # Retry with longer backoff
                wait_time = 5 * (attempt + 1)  # 5, 10, 15 seconds
                time.sleep(wait_time)
                continue
        
        except requests.exceptions.Timeout:
            # Retry on timeout
            time.sleep(2 ** attempt)
            continue
```

## Features

✅ **Automatic Retries** - Up to 3 attempts per request
✅ **Exponential Backoff** - Prevents overwhelming the API
✅ **Timeout Handling** - 30-second timeout per request
✅ **Rate Limit Handling** - Longer backoff for 429 errors
✅ **User Feedback** - Console logs show retry attempts
✅ **Graceful Degradation** - Returns helpful error messages

## User Experience

### Before (Without Retry Logic)
```
Upload resume → API Error 503 → Immediate failure ❌
```

### After (With Retry Logic)
```
Upload resume → API Error 503 → Retry in 1 sec → Success ✅
                                    or
                                 Retry in 2 sec → Success ✅
                                    or
                                 Retry in 4 sec → Success ✅
                                    or
                                 Return error message
```

## Console Output Example

When the API is overloaded, you'll see:

```
API overloaded (503). Retrying in 1 seconds... (Attempt 1/3)
API overloaded (503). Retrying in 2 seconds... (Attempt 2/3)
[Success on 3rd attempt]
```

## Configuration

### Adjust Retry Attempts

Edit `app.py` to change max retries:

```python
# Default: 3 attempts
return call_gemini_api(prompt)

# Custom: 5 attempts
return call_gemini_api(prompt, max_retries=5)
```

### Adjust Timeout

Edit `app.py` in `call_gemini_api()`:

```python
# Current: 30 seconds
response = requests.post(url, timeout=30)

# Change to: 60 seconds
response = requests.post(url, timeout=60)
```

## When to Expect 503 Errors

- **High traffic periods** - Many users using the API
- **API maintenance** - Google performing updates
- **Service issues** - Temporary outages
- **Rate limits** - Too many requests from your IP

## What Users See

### Successful Retry
- User uploads resume
- Sees loading spinner
- Waits a bit longer (5-15 seconds total)
- Gets results ✅

### Failed After Retries
- User uploads resume
- Sees loading spinner
- Gets error message: "Service temporarily unavailable. Please try again in a few moments."
- User can retry by uploading again

## Best Practices

1. **Be Patient** - Let the retries complete (up to 15 seconds)
2. **Don't Refresh** - Wait for the loading spinner to finish
3. **Retry Later** - If all retries fail, try again in a few minutes
4. **Check Status** - Visit https://status.cloud.google.com/ for API status

## Monitoring

### Check Console Logs

When running Flask, watch the console for:

```
API overloaded (503). Retrying in X seconds...
Rate limited (429). Retrying in X seconds...
Request timeout. Retrying in X seconds...
```

### Performance Metrics

- **Success Rate**: Should be 95%+ with retries
- **Average Wait Time**: 5-15 seconds with retries
- **Failure Rate**: < 5% (only after all retries exhausted)

## Troubleshooting

### Still Getting 503 Errors?

1. **Wait a few minutes** - API might be recovering
2. **Try a shorter resume** - Smaller requests are faster
3. **Try during off-peak hours** - Less traffic = better success
4. **Check API status** - Visit Google Cloud status page

### Getting Timeout Errors?

1. **Check internet connection** - Ensure stable connection
2. **Try again** - Temporary network issue
3. **Increase timeout** - Edit `app.py` and increase timeout value

### Rate Limited (429)?

1. **Wait longer** - Don't spam requests
2. **Space out uploads** - Wait 1-2 minutes between uploads
3. **Use different IP** - If on shared network

## Technical Details

### Exponential Backoff Formula

```
wait_time = 2 ^ attempt

Attempt 1: 2^0 = 1 second
Attempt 2: 2^1 = 2 seconds
Attempt 3: 2^2 = 4 seconds
```

### Rate Limit Backoff Formula

```
wait_time = 5 * (attempt + 1)

Attempt 1: 5 * 1 = 5 seconds
Attempt 2: 5 * 2 = 10 seconds
Attempt 3: 5 * 3 = 15 seconds
```

## Files Modified

✅ `app.py` - Added retry logic to `call_gemini_api()`

## Status

✅ **IMPLEMENTED AND ACTIVE**

The application now handles temporary API failures gracefully with automatic retries.

---

**Last Updated**: December 16, 2025
**Status**: Production Ready ✅

import time
import requests
from bs4 import BeautifulSoup

def analyze_url(url: str) -> dict:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    start_time = time.time()

    try:
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        response_time_ms = round((time.time() - start_time) * 1000, 2)
    except requests.exceptions.Timeout:
        raise ValueError("Target server took too long to respond (Timeout after 10s).")
    except requests.exceptions.ConnectionError:
        raise ValueError("Could not connect to the server. Please verify the URL or domain.")
    except requests.exceptions.RequestException as e:
        raise ValueError(f"Network error encountered: {str(e)}")

    content_type = response.headers.get("Content-Type", "").lower()
    if "text/html" not in content_type:
        clean_content_type = content_type.split(";")[0] if content_type else "Unknown"
        raise ValueError(f"Invalid content type '{clean_content_type}'. Page Pulse only audits HTML web pages.")

    soup = BeautifulSoup(response.text, "html.parser")

    # Title extraction
    title_tag = soup.find("title")
    title = title_tag.text.strip() if title_tag and title_tag.text else "No title tag found"

    # Meta Description extraction
    meta_desc_tag = soup.find("meta", attrs={"name": "description"}) or soup.find("meta", attrs={"property": "og:description"})
    meta_description = (
        meta_desc_tag.get("content", "").strip()
        if meta_desc_tag and meta_desc_tag.get("content")
        else "No meta description found"
    )

    # Tag Counts
    h1_count = len(soup.find_all("h1"))
    images = soup.find_all("img")
    total_images = len(images)
    images_missing_alt = sum(
        1 for img in images if not img.get("alt") or img.get("alt").strip() == ""
    )

    # Word Count Calculation
    for element in soup(["script", "style", "noscript", "svg", "header", "footer"]):
        element.extract()
    text_content = soup.get_text(separator=" ")
    word_count = len(text_content.split())

    # --- ENHANCED ENGINE: Health Score & Recommendations ---
    health_score = 100
    recommendations = []

    # Title Check
    if title == "No title tag found":
        health_score -= 20
        recommendations.append("❌ Add a primary <title> tag to improve search engine indexability.")
    elif len(title) < 10 or len(title) > 60:
        health_score -= 5
        recommendations.append("⚠️ Optimize title length (recommended: 10 to 60 characters).")

    # Meta Description Check
    if meta_description == "No meta description found":
        health_score -= 20
        recommendations.append("❌ Missing Meta Description. Add a meta description under 160 characters to boost search CTR.")

    # H1 Hierarchy Check
    if h1_count == 0:
        health_score -= 20
        recommendations.append("❌ Missing H1 tag. Include exactly one <h1> heading for proper document structure.")
    elif h1_count > 1:
        health_score -= 10
        recommendations.append("⚠️ Multiple H1 tags found. It is best practice to use only one <h1> per page.")

    # Image Alt Text Check
    if images_missing_alt > 0:
        penalty = min(20, images_missing_alt * 5)
        health_score -= penalty
        recommendations.append(f"⚠️ {images_missing_alt} image(s) missing 'alt' attributes. Add descriptive alt text for accessibility.")

    # Response Time Check
    if response_time_ms > 2000:
        health_score -= 15
        recommendations.append("⚠️ Slow server response time (>2000ms). Consider asset optimization or server-side caching.")

    if not recommendations:
        recommendations.append("🎉 Perfect score! This webpage follows SEO and accessibility best practices.")

    return {
        "url": response.url,
        "status_code": response.status_code,
        "response_time_ms": response_time_ms,
        "title": title,
        "meta_description": meta_description,
        "h1_count": h1_count,
        "images_missing_alt": images_missing_alt,
        "total_images": total_images,
        "word_count": word_count,
        "health_score": max(0, health_score),
        "recommendations": recommendations
    }
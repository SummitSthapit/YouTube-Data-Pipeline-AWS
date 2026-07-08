import boto3
import os

regions = ["CA", "DE", "FR", "GB", "IN", "JP", "KR", "MX", "RU", "US"]

s3 = boto3.client("s3")
bucket = "bronze-yt-bucket"

data_dir = "../Data/youtube_trending_historical_data"

for region in regions:
    lower = region.lower()

    csv_file = os.path.join(data_dir, f"{region}videos.csv")
    json_file = os.path.join(data_dir, f"{region}_category_id.json")

    s3.upload_file(
        csv_file,
        bucket,
        f"youtube/raw_stats/region={lower}/{region}videos.csv"
    )

    s3.upload_file(
        json_file,
        bucket,
        f"youtube/raw_stats_reference/region={lower}/{region}_category_id.json"
    )

print("Done!")
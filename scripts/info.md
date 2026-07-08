Bronze bucket name = bronze-yt-bucket
Silver bucket name = silver-yt-bucket
Gold bucket name = gold-yt-bucket
Script bucekrt name = scripts-yt-bucket
Athena result bucket name = glue-athena-query-result-yt

sns topic arn = arn:aws:sns:us-east-1:119306256890:yt-pipeline-alerts

Bronze glue database = yt-bronze-piepline
Silver glue database = yt-silver-piepline
Gold glue database = yt-gold-piepline

#job parameter bronze-to-silver job name = yt-pipeline-bronze-to-silver
--bronze_database = yt-bronze-piepline
--bronze_table = raw_stats
--silver_database = yt-silver-piepline
--silver_bucket = silver-yt-bucket
--silver_table = clean_stats

#job parameter silver-to-gold job name = yt-pipeline-silver-to-gold
--silver_database = yt-silver-piepline
--gold_bucket = gold-yt-bucket
--gold_database =  yt-gold-piepline

ingesation_lambda_arn = arn:aws:lambda:us-east-1:119306256890:function:yt-data-api-ingestion
json_to_parquet_arn = arn:aws:lambda:us-east-1:119306256890:function:yt-pipeline-json-to-parquet
data_quality_arm = arn:aws:lambda:us-east-1:119306256890:function:yt-data-data-quality
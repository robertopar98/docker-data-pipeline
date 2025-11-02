# Use the official Spark image
FROM spark:4.0.1

# Copy the JDBC driver from your repo into the image
COPY jars/postgresql-42.7.3.jar /opt/spark/jars/

# Keep container alive
CMD ["bash", "-lc", "tail -f /dev/null"]

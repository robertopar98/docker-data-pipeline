# Use the official Spark image
FROM spark:4.0.1

# Switch to root user to install packages
USER root

# Install python3-pip (in case it’s missing) and PyYAML
RUN apt-get update && apt-get install -y python3-pip && pip install PyYAML

# Copy the JDBC driver from your repo into the image
COPY jars/postgresql-42.7.3.jar /opt/spark/jars/

# Keep container alive
CMD ["bash", "-lc", "tail -f /dev/null"]

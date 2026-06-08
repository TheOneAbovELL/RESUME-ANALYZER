import pymysql

DATABASE_NAME = 'resume_advisor'


def connect_db():
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='root@MySQL4admin',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor,
    )
    with connection.cursor() as cursor:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME};")
        cursor.execute(f"USE {DATABASE_NAME};")
    create_tables(connection)
    return connection


def create_tables(connection):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS user_data (
                ID INT NOT NULL AUTO_INCREMENT,
                sec_token VARCHAR(20) NOT NULL,
                ip_add VARCHAR(50) NULL,
                host_name VARCHAR(50) NULL,
                dev_user VARCHAR(50) NULL,
                os_name_ver VARCHAR(50) NULL,
                latlong VARCHAR(50) NULL,
                city VARCHAR(50) NULL,
                state VARCHAR(50) NULL,
                country VARCHAR(50) NULL,
                act_name VARCHAR(50) NOT NULL,
                act_mail VARCHAR(50) NOT NULL,
                act_mob VARCHAR(20) NOT NULL,
                Name VARCHAR(500) NOT NULL,
                Email_ID VARCHAR(500) NOT NULL,
                resume_score VARCHAR(8) NOT NULL,
                Timestamp VARCHAR(50) NOT NULL,
                Page_no VARCHAR(5) NOT NULL,
                Predicted_Field BLOB NOT NULL,
                User_level BLOB NOT NULL,
                Actual_skills BLOB NOT NULL,
                Recommended_skills BLOB NOT NULL,
                Recommended_courses BLOB NOT NULL,
                pdf_name VARCHAR(50) NOT NULL,
                PRIMARY KEY (ID)
            );
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS user_feedback (
                ID INT NOT NULL AUTO_INCREMENT,
                feed_name VARCHAR(50) NOT NULL,
                feed_email VARCHAR(50) NOT NULL,
                feed_score VARCHAR(5) NOT NULL,
                comments VARCHAR(100) NULL,
                Timestamp VARCHAR(50) NOT NULL,
                PRIMARY KEY (ID)
            );
            """
        )
    connection.commit()


def insert_user_data(connection, record):
    insert_sql = """
    INSERT INTO user_data (
        sec_token, ip_add, host_name, dev_user, os_name_ver, latlong,
        city, state, country, act_name, act_mail, act_mob, Name,
        Email_ID, resume_score, Timestamp, Page_no, Predicted_Field,
        User_level, Actual_skills, Recommended_skills, Recommended_courses,
        pdf_name
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    with connection.cursor() as cursor:
        cursor.execute(insert_sql, record)
    connection.commit()


def insert_feedback(connection, record):
    insert_sql = """
    INSERT INTO user_feedback (feed_name, feed_email, feed_score, comments, Timestamp)
    VALUES (%s, %s, %s, %s, %s)
    """
    with connection.cursor() as cursor:
        cursor.execute(insert_sql, record)
    connection.commit()

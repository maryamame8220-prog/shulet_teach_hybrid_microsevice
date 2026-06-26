MYSQL_DATABASE_URL=mysql+pymysql://shule_dev:dev_shule_pass@local_mysql_db:3306/zanzibar_academy_local
      - SUPABASE_URL=SUPABASE_URL
      - SUPABASE_KEY=SUPABASE_KEY
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

volumes:
  mysql_local_data
namespace SmartRetailPlatform.Data;

public static class DbConfig
{
    public static string ConnectionString =>
        "Host=localhost;Port=5432;Database=smart_retail_db;Username=postgres;Password="
        + (Environment.GetEnvironmentVariable("DB_PASSWORD")
           ?? throw new InvalidOperationException("DB_PASSWORD environment variable is not set."));
}
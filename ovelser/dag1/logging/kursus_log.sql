CREATE TABLE dbo.kursus_log (
    tidspunkt_utc datetime2 NOT NULL,
    niveau nvarchar(20) NOT NULL,
    besked nvarchar(1000) NOT NULL
);

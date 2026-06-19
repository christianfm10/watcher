import asyncio
from monitor.monitor import Monitor, MonitorConfig
from shared_lib.database.db_manager import get_async_db_manager


async def main():
    db = await get_async_db_manager("sqlite+aiosqlite:///database.db")
    # Initialize DB connection pool
    monitor = Monitor(
        MonitorConfig(
            use_rich=False,
            # subscriptions={"cluster", "pulse", "pumpportal", "migrations"},
            # subscriptions={"cluster"},
            # subscriptions={"pulse"},
            # subscriptions={"cluster", "migrations"},
            subscriptions={"cluster", "pulse"},
            save_to_db=True,
            fetch_metadata=False,
            refresh_token="",
            load_cookies=False,
            timeout_only=True,
            buffer_timeout=10,
        ),
        manager=db,
    )
    await monitor.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass

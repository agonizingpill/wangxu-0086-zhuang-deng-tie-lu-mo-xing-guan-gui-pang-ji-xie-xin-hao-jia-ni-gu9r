# 桩灯 · 铁路模型馆轨旁机械信号架逆光复验

柳港微缩铁路馆用模型信号架给儿童解释图形识别。展示柜有近看与斜看两种位置，换盖后有时只验证色卡，逆光仍会遮掉轮廓。模型展台的机械件查验还容易误用上一处灯罩的证明。这个纯后端登记实物、每次安装、两角度实照和独立复演许可，仅用于虚构展品。

```sh
cp .env.example .env
docker compose up -d --build --wait
docker compose exec -T backend python -m scripts.seed_demo
curl http://127.0.0.1:18665/health
docker compose down -v --remove-orphans
```

网关 18665，FastAPI 19665，PostgreSQL 18165，接口文档 `/openapi.json`。Python 3.11、FastAPI、scikit-learn、SQL 队列 worker、Redis 心跳和 Nginx。也可在 `backend` 安装 requirements，配置 `DATABASE_URL`、`REDIS_URL`、`JWT_SECRET`、`PROJECT_ID`，启动 API 和 `python -m core.queue_worker`。默认启用 `SEED_DEMO`。admin、operator、viewer 的口令分别是 admin-wangxu-demo、operator-wangxu-demo、viewer-wangxu-demo。主管登记型号与签发，操作员记录物理安装与两侧展示，三角色可读取结果。

1. 09:00 找 `DISPLAY-X`、轨段 `TRACK-XS` 和实物罩 `LAMP-H17`。
2. 在 `ALIGN-M1` 录近侧实照，模型判断可见。斜侧实照 `SKEW-ORI` 逆光失败，复演签不出。
3. 更换展品贴片为 `CHIP-B2` 并记录 `ALIGN-M2`，旧两角度失效。
4. 10:00 重测近侧与斜侧。斜侧虽经过模型，但误呈现 `amber_bar`，退回。
5. 用正确 `green_disc` 重录斜侧现场凭号。
6. 10:25 主管签 `RAIL-CLEAR`，两侧实照与装件历史固定。

归档数值含对比度、正光与背景的比例、后向散射。标准化后三列送 RBF SVC，返回可见分类、支持向量数、距离边界分和训练摘要。至少 24 条训练样本且两类各 6 条。范围、阈值与轨段均为模拟。状态及图形类型见迁移 010/020/030、`domain/display_book.py`、`domain/clearances.py`。许可证见 LICENSE。

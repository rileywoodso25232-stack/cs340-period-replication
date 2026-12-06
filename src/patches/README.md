# 上游源码补丁

现有[IPC兼容补丁](teammate-ipc-compat/README.md)包含 period.diff 和 serial.diff，来源、应用检查和独立运行记录见该目录说明。

[正式表一Serial来源说明](../../docs/table1-final/driver-provenance/README.md)保存另一批归档中的原始驱动与差异记录。使用前核对对应目标ABI和来源；补丁可应用不等于证明与论文实现完全等价。

每个补丁应注明所基于的提交、受影响的文件、修改目的和应用命令。

验证“重新获取固定版本源码，再应用补丁”能够恢复修改后的源码。
保留上游许可证和版权声明。

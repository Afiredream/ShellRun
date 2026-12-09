#![cfg_attr(target_os = "windows", windows_subsystem = "windows")]
use std::{env, fs, path::PathBuf, process::Command};

fn main() {
    let 文件路径 = env::current_exe().unwrap();
    let 文件目录 = 文件路径.parent().unwrap();
    let 文件名称 = 文件路径.file_stem().unwrap();
    let 脚本路径: PathBuf = 文件目录.join(文件名称).with_extension("ps1");

    if !fs::exists(&脚本路径).unwrap_or(false) {
        return;
    }

    Command::new("pwsh")
    .arg("-File")
    .arg(&脚本路径)
    .status()
    .unwrap();
}

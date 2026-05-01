#[derive(Debug)] 
pub enum LogLevel {
    Info,
    Warn,
    Error,
}

#[derive(Debug)]
pub struct LogEntry {
    pub timestamp: String,
    pub level: LogLevel,
    pub method: String,
    pub path: String,
    pub code: u16,
}

impl LogEntry {
    pub fn parse_line(line: &str) -> Option<Self> {
      let mut parts = line.split(" - ");

      let timestamp = parts.next()?;
      let level_str = parts.next()?;
      let method = parts.next()?;
      let path = parts.next()?;
      let code_str = parts.next()?;
      
      let level = match level_str {
          "INFO" => LogLevel::Info,
          "WARN" => LogLevel::Warn,
          "ERROR" => LogLevel::Error,
          _ => return None,
      };


      let code = code_str.parse::<u16>().ok()?;

      Some(LogEntry { timestamp: timestamp.to_string(), level, method: method.to_string(), path: path.to_string(), code })

    }
}
mod content;

use pumpkin_plugin_api::{Context, Plugin, PluginId, PluginMetadata};

struct Home;

impl Plugin for Home {
    fn new() -> Self {
        Home
    }

    fn metadata(&self) -> PluginMetadata {
        PluginMetadata {
            name: "NexusHome".into(),
            version: env!("CARGO_PKG_VERSION").into(),
            authors: vec!["NexusStudios".into()],
            description: "Furniture and decorations for vanilla clients".into(),
            dependencies: vec!["NexusBridge".into()],
            permissions: vec![],
        }
    }

    async fn on_load(&self, _context: Context) -> pumpkin_plugin_api::Result<()> {
        content::content().register().await?;
        tracing::info!("NexusHome furniture registered");
        Ok(())
    }

    // Furniture is handled entirely by NexusBridge.
    async fn handle_ipc_message(
        &self,
        _sender: PluginId,
        _message: Vec<u8>,
    ) -> Result<Vec<u8>, String> {
        Err("NexusHome takes no messages".into())
    }
}

pumpkin_plugin_api::register_plugin!(Home);

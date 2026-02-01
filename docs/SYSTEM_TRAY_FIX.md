# ✅ System Tray Icon - Solução Completa

## 🐛 Problema Original

### Sintoma
- Aplicação desaparecia completamente ao usar `hide()`
- Não aparecia na barra de tarefas do Windows
- Não aparecia na bandeja do sistema (seta para cima)
- **Ctrl + *** não conseguia trazer a janela de volta

### Causa Raiz
```python
# ❌ PROBLEMA: hide() remove janela completamente
def _toggle_visibility(self):
    if self.isVisible():
        self.hide()  # Janela desaparece do sistema
    else:
        self.showNormal()  # Não funciona se não há referência
```

**Resultado:**
- Janela oculta não fica na barra de tarefas
- Não fica na bandeja do sistema
- Hotkey não consegue trazer de volta (janela "perdida")

## ✅ Solução Implementada

### 1. **System Tray Icon**

Adicionado ícone na bandeja do sistema (área de notificação do Windows):

```python
def _setup_tray_icon(self):
    """Configura ícone na bandeja do sistema"""
    # Cria ícone
    self.tray_icon = QSystemTrayIcon(self)
    self.tray_icon.setIcon(
        self.style().standardIcon(
            self.style().StandardPixmap.SP_ComputerIcon
        )
    )
    
    # Cria menu de contexto
    tray_menu = QMenu()
    
    # Opções do menu
    show_action = QAction("Mostrar/Ocultar", self)
    show_action.triggered.connect(self._toggle_visibility)
    tray_menu.addAction(show_action)
    
    new_chat_action = QAction("Nova Conversa", self)
    new_chat_action.triggered.connect(self.new_chat)
    tray_menu.addAction(new_chat_action)
    
    tray_menu.addSeparator()
    
    quit_action = QAction("Sair", self)
    quit_action.triggered.connect(QApplication.quit)
    tray_menu.addAction(quit_action)
    
    # Ativa
    self.tray_icon.setContextMenu(tray_menu)
    self.tray_icon.activated.connect(self._on_tray_activated)
    self.tray_icon.show()
```

### 2. **Callback de Clique**

```python
def _on_tray_activated(self, reason):
    """Callback quando clica no ícone da bandeja"""
    if reason == QSystemTrayIcon.ActivationReason.Trigger:
        # Clique simples: toggle visibility
        self._toggle_visibility()
```

### 3. **Toggle Visibility Melhorado**

```python
def _toggle_visibility(self):
    """Toggle visibilidade da janela"""
    # Se está minimizada ou oculta, mostra
    if self.isMinimized() or not self.isVisible():
        self.showNormal()
        self.activateWindow()
        self.raise_()  # Traz para frente
        self.input_field.setFocus()
        logger.debug("Janela exibida")
    else:
        # Se está visível e não minimizada, oculta
        self.hide()
        logger.debug("Janela ocultada")
```

## 📊 Como Funciona Agora

### Fluxo de Uso

#### 1. **Ocultar Janela**
```
Janela visível → Clica [−] ou Ctrl+*
    ↓
Janela oculta (hide())
    ↓
Ícone permanece na bandeja do sistema ✅
```

#### 2. **Mostrar Janela**
```
Opção A: Ctrl+*
    ↓
_toggle_visibility() chamado
    ↓
showNormal() + raise_() + setFocus()
    ↓
Janela aparece na frente ✅

Opção B: Clique no ícone da bandeja
    ↓
_on_tray_activated() → _toggle_visibility()
    ↓
Janela aparece na frente ✅

Opção C: Botão direito no ícone → "Mostrar/Ocultar"
    ↓
Menu de contexto → _toggle_visibility()
    ↓
Janela aparece na frente ✅
```

### Menu de Contexto (Botão Direito)

```
┌─────────────────────────┐
│ 🖥️ Ollama AI Chat      │
├─────────────────────────┤
│ ▶️ Mostrar/Ocultar      │
│ ✨ Nova Conversa        │
│ ─────────────────────   │
│ ❌ Sair                 │
└─────────────────────────┘
```

## ✅ Benefícios

### 1. **Sempre Acessível**
- ✅ Ícone sempre visível na bandeja
- ✅ Não desaparece do sistema
- ✅ Fácil de encontrar

### 2. **Múltiplas Formas de Acesso**
- ✅ **Ctrl + *** (hotkey global)
- ✅ **Clique simples** no ícone
- ✅ **Menu de contexto** (botão direito)

### 3. **Controle Completo**
- ✅ Mostrar/Ocultar
- ✅ Nova Conversa direto da bandeja
- ✅ Sair da aplicação

### 4. **Comportamento Profissional**
- ✅ Como apps profissionais (Discord, Slack, etc.)
- ✅ Não polui barra de tarefas
- ✅ Sempre disponível quando precisa

## 🔧 Arquivos Modificados

### `app.py`

#### Imports
```python
from PyQt6.QtWidgets import (
    ..., QSystemTrayIcon, QMenu
)
from PyQt6.QtGui import QIcon, QAction
```

#### `__init__`
```python
self._setup_tray_icon()  # Novo método
```

#### Novos Métodos
```python
def _setup_tray_icon(self):
    # Cria ícone na bandeja

def _on_tray_activated(self, reason):
    # Callback de clique
```

#### Método Atualizado
```python
def _toggle_visibility(self):
    # Detecta minimizado + raise_()
```

## 🎯 Teste Agora!

### 1. **Ocultar**
- Clique no botão **[−]** ou
- Pressione **Ctrl + ***

**Resultado:** Janela oculta, ícone na bandeja ✅

### 2. **Mostrar**
- Pressione **Ctrl + *** ou
- Clique no ícone da bandeja ou
- Botão direito → "Mostrar/Ocultar"

**Resultado:** Janela aparece na frente ✅

### 3. **Menu de Contexto**
- Botão direito no ícone da bandeja
- Veja opções: Mostrar, Nova Conversa, Sair

**Resultado:** Menu funcional ✅

## 📝 Localização do Ícone

### Windows 11
```
Barra de Tarefas (canto inferior direito)
    ↓
Seta para cima (^)
    ↓
Área de notificação
    ↓
🖥️ Ícone do Ollama AI Chat
```

### Windows 10
```
Barra de Tarefas (canto inferior direito)
    ↓
Seta para cima (^)
    ↓
Ícones ocultos
    ↓
🖥️ Ícone do Ollama AI Chat
```

## ✅ Checklist de Funcionalidades

- [x] System Tray Icon criado
- [x] Menu de contexto funcional
- [x] Clique simples toggle visibility
- [x] Ctrl + * funciona sempre
- [x] raise_() traz janela para frente
- [x] Ícone sempre visível na bandeja
- [x] Opção "Sair" no menu
- [x] Opção "Nova Conversa" no menu

## 🚀 Próximas Melhorias (Opcional)

### Ícone Personalizado
```python
# Criar ícone .ico personalizado
icon = QIcon("icon.ico")
self.tray_icon.setIcon(icon)
```

### Notificações
```python
# Mostrar notificação ao ocultar
self.tray_icon.showMessage(
    "Ollama AI Chat",
    "Aplicação minimizada para bandeja",
    QSystemTrayIcon.MessageIcon.Information,
    2000  # 2 segundos
)
```

### Tooltip
```python
# Adicionar tooltip ao ícone
self.tray_icon.setToolTip("Ollama AI Chat - Ctrl+* para mostrar")
```

---

**Status:** ✅ **FUNCIONANDO** - System Tray Icon implementado com sucesso!

# Alpha — Centro de Autonomía y Mantenimiento

## Estado de esta entrega

Este repositorio contiene actualmente solo el README inicial. El código de la
aplicación indicado por el propietario está en el dispositivo, en
`/storage/emulated/0/Alpha-apk`, y no está incluido en este repositorio.
Por eso esta entrega instala la primera capa de gobierno y validación, pero
todavía no afirma que Alpha ya pueda repararse o actualizarse desde dentro de
la aplicación.

## Flujo objetivo

1. Recibir una instrucción del propietario y convertirla en un plan verificable.
2. Inventariar el repositorio, los módulos afectados y sus dependencias.
3. Crear una rama de trabajo; nunca modificar directamente `main`.
4. Respaldar los archivos locales antes de aplicar cambios.
5. Aplicar únicamente los cambios autorizados y registrar un diff.
6. Ejecutar pruebas unitarias, integración, análisis estático y comprobaciones
   de seguridad.
7. Si todo pasa, abrir un Pull Request con resumen, archivos y resultados.
8. Mantener el PR sin fusionar hasta la aprobación del propietario.
9. Tras una actualización instalada, verificar salud y permitir rollback ante
   fallos.

## Componentes previstos

- GitHub Connector: repositorios, ramas, commits, PR y releases.
- Self-Healing Engine: diagnóstico, plan de reparación, ejecución acotada y rollback.
- Auto Update Manager: actualizaciones verificadas de módulos y APK.
- Instruction Engine: transforma instrucciones en tareas y criterios de aceptación.
- Integrity Guardian: política de autorización, auditoría y protección.

## Límites de seguridad

- Las rutas protegidas están definidas en `policy/maintenance-policy.json`.
- Los cambios en núcleo, orquestador, seguridad, autenticación, permisos,
  configuración CyberLab, firma y workflows requieren revisión del propietario.
- La autorización para una modificación protegida no permite fusionarla
  automáticamente.
- No se guardan claves, tokens ni contraseñas en el repositorio.
- Las actualizaciones APK deben conservar la firma válida y requerir aprobación
  antes de distribuirse.
- Las acciones automáticas deben operar con permisos mínimos y objetivos
  expresamente autorizados.

## Integración pendiente

Para activar las funciones dentro de Alpha hay que incorporar esta capa al
código real de `/storage/emulated/0/Alpha-apk`, enlazarla con
`AlphaOrchestrator`, su almacén de contexto, CyberLab y el gestor de APK, y
ejecutar las pruebas en Termux/Android. El repositorio GitHub vacío no permite
validar esas integraciones ni compilar el APK principal.

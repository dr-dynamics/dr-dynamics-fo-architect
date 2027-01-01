# Admin install note: Dr Dynamics F&O Assistant

For Microsoft 365 administrators who install the agent from the ZIP file rather than from the Agent Store.

## What you are installing

- **What it is:** an agent for Microsoft Copilot (a declarative agent), in `dr-dynamics-2.3.0-copilot.zip`. It has three skills (architect, review, sql) and one action with twelve tools. Eight look up standard Dynamics 365 finance and operations objects in the public Dr Dynamics F&O Reference, and three explain error messages. These eleven only read. The twelfth sends feedback about an answer to Dr Dynamics, and only after the user agrees.
- **Access:** no sign-in and no app registration. It reads nothing from your tenant and nothing from your Dynamics 365 environment.
- **Data sent:** the text of an error message that a user pastes goes to the Dr Dynamics server to find the explanation. It is not stored. Ask users to remove names and numbers first. Feedback is stored without a name or an account.
- **Licences:** works for users with Microsoft 365 Copilot Chat. No Microsoft 365 Copilot licence is required.
- **Network:** the action calls the Dr Dynamics server at mcp.drdynamics.co.uk over HTTPS. The agent's web search is limited to learn.microsoft.com.

## Before you start

- You need a Global Administrator or AI Administrator role in the Microsoft 365 admin center. In the Teams admin center, Teams Administrator also works.
- Custom app upload must be allowed in your organisation. In the Teams admin center, go to Teams apps > Manage apps > Actions > Org-wide app settings, then Custom apps. Changes can take a few hours to apply.

## Upload the ZIP to your organisation catalog

1. In the Microsoft 365 admin center, go to **Agents** > **All agents** and select **Add agent** (some tenants show **Upload custom agent**).
2. Choose `dr-dynamics-2.3.0-copilot.zip`. The file is validated. Select **Next**.
3. Check the name (Dr Dynamics F&O Assistant), the icon and the host products.
4. Under **Publish**, choose who can install the agent: everyone, or specific users or groups. For a pilot, choose a single test group or **Just me**.
5. Optional: under **Deploy**, choose who gets it preinstalled.
6. Select **Next**, review, and finish.

To do the same in the Teams admin center, go to Teams apps > Manage apps, select **Upload new app**, then allow the app and assign it with an app setup policy.

## Approve and assign users

- If your tenant sends custom agents for review, open the request under **Agents** > **All agents** > **Requests**, check the details and approve it.
- To change who can use it later, open the agent in **Agents** > **All agents** and edit its users. **Available to** controls who can install it. **Installed to** controls who gets it preinstalled.
- The agent asks for no Microsoft Graph or Entra ID permissions, so no admin consent is needed.

## What users see

- The agent appears in Copilot Chat under Agents as "Dr Dynamics F&O Assistant", with eight conversation starters and the disclaimer at the bottom.
- **Tell users to open the agent from Agents.** In Copilot Chat (on the web, in the Windows app, in Teams or in the Outlook Copilot pane), they open the Copilot sidebar, select **Agents**, then **Dr Dynamics F&O Assistant**, and ask their question in that chat. A conversation starter works too. Copilot doesn't pass questions typed in the main Copilot chat to the agent on its own. Those questions get Copilot's general answer, without the agent's checks or citations. In our tests on accounts without a Copilot licence, typing @ didn't show an agent picker, so don't rely on @mention.
- To keep the agent at the top of users' Agents list, pin it for them. In the Microsoft 365 admin center, go to **Agents** > **All agents**, open the **...** menu, select **Manage pinned agents**, then **Pin agent**. You can pin it for everyone or for chosen users or groups. This needs the AI Administrator role, works only for an agent that is deployed to users, and can take up to six hours to show.
- The first time it looks something up, Copilot asks each user once to allow the connection to Dr Dynamics F&O Assistant. The user selects **Allow**. They can withdraw this later in Copilot settings.

## Update

Upload the new ZIP to the same agent. The app id stays the same between versions, so it replaces the existing agent and users keep it. Version 2.3.0 has a new name: until then the agent was called Dr Dynamics F&O Architect.

## Remove it

- **Stop new use:** open the agent in **Agents** > **All agents** and select **Block**. Blocking also removes it for users who already have it.
- **Uninstall:** select the agent and choose **Uninstall** to remove it from the users or groups it was installed for.
- **Delete:** select **Delete** to take it out of your catalog. Deleted agents can be restored for 30 days.

Removing the agent leaves nothing behind in your tenant: it stores no data there.

## Support

https://www.drdynamics.co.uk/contact

Independent work by Dr Dynamics Ltd. Not affiliated with or endorsed by Microsoft.

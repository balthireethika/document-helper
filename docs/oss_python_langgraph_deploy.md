SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/deploy

**provides fully managed infrastructure for stateful, long-running agents with persistent state and background execution.**

[LangSmith Cloud](https://docs.langchain.com/langsmith/deploy-to-cloud)

## LangSmith Cloud

This section walks through deploying your agent to LangSmith Cloud from a GitHub repository. LangSmith handles infrastructure, scaling, and operational concerns.

### Prerequisites

Before you begin, ensure you have the following:

- A [GitHub account](https://github.com/)
- A [LangSmith account](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-deploy) (free to sign up)

### Deploy your agent

#### 1. Create a repository on GitHub

Your application’s code must reside in a GitHub repository to be deployed on LangSmith. Both public and private repositories are supported. For this quickstart, first make sure your app is LangGraph-compatible by following the

[local server setup guide](https://docs.langchain.com/oss/python/langgraph/studio#set-up-local-agent-server). Then, push your code to the repository.

#### 2. Deploy to LangSmith

1

Navigate to Agent Servers

Log in to

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-deploy). In the left sidebar, select**Agent Servers**.

2

Create an Agent Server

Click the

**+ Agent Server**button. A pane will open where you can fill in the required fields.

3

Link repository

If you are a first time user or adding a private repository that has not been previously connected, click the

**Add new account**button and follow the instructions to connect your GitHub account.

4

Deploy repository

Select your application’s repository. Click

**Submit**to deploy. This may take about 15 minutes to complete. You can check the status in the**Agent Server details**view.

#### 3. Test your application in Studio

Once your application is deployed:

1. Select the Agent Server you just created to view more details.
2. Click the **Studio** button in the top right corner. Studio will open to display your graph.

#### 4. Get the API URL for your Agent Server

In the

**Agent Server details**view in LangSmith, find the

**URL**row. Click

**Copy Agent Server URL**to copy the address to your clipboard.

#### 5. Test the API

You can now test the API:

- Python
- Rest API

<!--THE END-->

1. Install LangGraph SDK:

<!--THE END-->

1. Send a message to the agent:

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.
import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Textarea } from './ui/textarea';
import { Badge } from './ui/badge';
import { Progress } from './ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import { 
  Bot, 
  Brain, 
  Code, 
  Database, 
  Settings, 
  Play, 
  Pause, 
  Square,
  Activity,
  Zap,
  FileText,
  MessageSquare
} from 'lucide-react';

const AgentDashboard = () => {
  const [agents, setAgents] = useState([
    {
      id: 1,
      name: 'Code Generator Agent',
      status: 'active',
      type: 'code_generation',
      progress: 75,
      lastActivity: '2 minutes ago',
      description: 'Generates production-ready code from specifications'
    },
    {
      id: 2,
      name: 'Data Analysis Agent',
      status: 'idle',
      type: 'data_analysis',
      progress: 0,
      lastActivity: '1 hour ago',
      description: 'Analyzes datasets and generates insights'
    },
    {
      id: 3,
      name: 'System Orchestrator',
      status: 'running',
      type: 'orchestration',
      progress: 45,
      lastActivity: '30 seconds ago',
      description: 'Coordinates multiple AI agents and workflows'
    }
  ]);

  const [newAgentConfig, setNewAgentConfig] = useState({
    name: '',
    type: 'code_generation',
    description: '',
    prompt: ''
  });

  const [systemMetrics, setSystemMetrics] = useState({
    totalAgents: 3,
    activeAgents: 2,
    completedTasks: 127,
    systemLoad: 68
  });

  const agentTypes = [
    { value: 'code_generation', label: 'Code Generation', icon: Code },
    { value: 'data_analysis', label: 'Data Analysis', icon: Database },
    { value: 'orchestration', label: 'Orchestration', icon: Bot },
    { value: 'nlp', label: 'Natural Language Processing', icon: MessageSquare }
  ];

  const getStatusColor = (status) => {
    switch (status) {
      case 'active': return 'bg-green-500';
      case 'running': return 'bg-blue-500';
      case 'idle': return 'bg-yellow-500';
      case 'error': return 'bg-red-500';
      default: return 'bg-gray-500';
    }
  };

  const handleAgentAction = (agentId, action) => {
    setAgents(prev => prev.map(agent => {
      if (agent.id === agentId) {
        switch (action) {
          case 'start':
            return { ...agent, status: 'running' };
          case 'pause':
            return { ...agent, status: 'idle' };
          case 'stop':
            return { ...agent, status: 'idle', progress: 0 };
          default:
            return agent;
        }
      }
      return agent;
    }));
  };

  const createNewAgent = () => {
    if (!newAgentConfig.name || !newAgentConfig.description) return;

    const newAgent = {
      id: agents.length + 1,
      name: newAgentConfig.name,
      status: 'idle',
      type: newAgentConfig.type,
      progress: 0,
      lastActivity: 'Just created',
      description: newAgentConfig.description
    };

    setAgents(prev => [...prev, newAgent]);
    setNewAgentConfig({ name: '', type: 'code_generation', description: '', prompt: '' });
  };

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold flex items-center gap-2">
            <Brain className="h-8 w-8 text-blue-600" />
            AI Agentic Systems Dashboard
          </h1>
          <p className="text-gray-600 mt-1">Manage and monitor your AI agents</p>
        </div>
        <Button className="flex items-center gap-2">
          <Zap className="h-4 w-4" />
          Deploy New Agent
        </Button>
      </div>

      {/* System Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Total Agents</p>
                <p className="text-2xl font-bold">{systemMetrics.totalAgents}</p>
              </div>
              <Bot className="h-8 w-8 text-blue-500" />
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Active Agents</p>
                <p className="text-2xl font-bold text-green-600">{systemMetrics.activeAgents}</p>
              </div>
              <Activity className="h-8 w-8 text-green-500" />
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Completed Tasks</p>
                <p className="text-2xl font-bold">{systemMetrics.completedTasks}</p>
              </div>
              <FileText className="h-8 w-8 text-purple-500" />
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">System Load</p>
                <p className="text-2xl font-bold">{systemMetrics.systemLoad}%</p>
              </div>
              <Settings className="h-8 w-8 text-orange-500" />
            </div>
            <Progress value={systemMetrics.systemLoad} className="mt-2" />
          </CardContent>
        </Card>
      </div>

      {/* Main Content */}
      <Tabs defaultValue="agents" className="space-y-4">
        <TabsList>
          <TabsTrigger value="agents">Active Agents</TabsTrigger>
          <TabsTrigger value="create">Create Agent</TabsTrigger>
          <TabsTrigger value="logs">System Logs</TabsTrigger>
        </TabsList>

        <TabsContent value="agents" className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {agents.map(agent => {
              const TypeIcon = agentTypes.find(type => type.value === agent.type)?.icon || Bot;
              
              return (
                <Card key={agent.id} className="relative">
                  <CardHeader className="pb-3">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center gap-2">
                        <TypeIcon className="h-5 w-5" />
                        <CardTitle className="text-lg">{agent.name}</CardTitle>
                      </div>
                      <Badge 
                        variant="secondary" 
                        className={`${getStatusColor(agent.status)} text-white`}
                      >
                        {agent.status}
                      </Badge>
                    </div>
                    <CardDescription>{agent.description}</CardDescription>
                  </CardHeader>
                  
                  <CardContent className="space-y-4">
                    {agent.progress > 0 && (
                      <div>
                        <div className="flex justify-between text-sm mb-1">
                          <span>Progress</span>
                          <span>{agent.progress}%</span>
                        </div>
                        <Progress value={agent.progress} />
                      </div>
                    )}
                    
                    <div className="text-sm text-gray-600">
                      Last activity: {agent.lastActivity}
                    </div>
                    
                    <div className="flex gap-2">
                      <Button 
                        size="sm" 
                        variant="outline"
                        onClick={() => handleAgentAction(agent.id, 'start')}
                        disabled={agent.status === 'running'}
                      >
                        <Play className="h-3 w-3" />
                      </Button>
                      <Button 
                        size="sm" 
                        variant="outline"
                        onClick={() => handleAgentAction(agent.id, 'pause')}
                        disabled={agent.status === 'idle'}
                      >
                        <Pause className="h-3 w-3" />
                      </Button>
                      <Button 
                        size="sm" 
                        variant="outline"
                        onClick={() => handleAgentAction(agent.id, 'stop')}
                      >
                        <Square className="h-3 w-3" />
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </TabsContent>

        <TabsContent value="create" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle>Create New AI Agent</CardTitle>
              <CardDescription>
                Configure a new AI agent for your system
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="text-sm font-medium">Agent Name</label>
                  <Input
                    placeholder="Enter agent name"
                    value={newAgentConfig.name}
                    onChange={(e) => setNewAgentConfig(prev => ({ ...prev, name: e.target.value }))}
                  />
                </div>
                <div>
                  <label className="text-sm font-medium">Agent Type</label>
                  <select 
                    className="w-full p-2 border rounded-md"
                    value={newAgentConfig.type}
                    onChange={(e) => setNewAgentConfig(prev => ({ ...prev, type: e.target.value }))}
                  >
                    {agentTypes.map(type => (
                      <option key={type.value} value={type.value}>
                        {type.label}
                      </option>
                    ))}
                  </select>
                </div>
              </div>
              
              <div>
                <label className="text-sm font-medium">Description</label>
                <Input
                  placeholder="Describe what this agent does"
                  value={newAgentConfig.description}
                  onChange={(e) => setNewAgentConfig(prev => ({ ...prev, description: e.target.value }))}
                />
              </div>
              
              <div>
                <label className="text-sm font-medium">System Prompt</label>
                <Textarea
                  placeholder="Enter the system prompt for this agent"
                  value={newAgentConfig.prompt}
                  onChange={(e) => setNewAgentConfig(prev => ({ ...prev, prompt: e.target.value }))}
                  rows={4}
                />
              </div>
              
              <Button onClick={createNewAgent} className="w-full">
                Create Agent
              </Button>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="logs" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle>System Logs</CardTitle>
              <CardDescription>Recent system activity and agent logs</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-2 font-mono text-sm">
                <div className="text-green-600">[2024-01-15 10:30:15] Agent 'Code Generator Agent' started task execution</div>
                <div className="text-blue-600">[2024-01-15 10:29:45] System Orchestrator coordinating 3 agents</div>
                <div className="text-yellow-600">[2024-01-15 10:28:30] Data Analysis Agent entered idle state</div>
                <div className="text-green-600">[2024-01-15 10:27:12] Task completed: Generate Flask API endpoints</div>
                <div className="text-blue-600">[2024-01-15 10:25:00] New agent deployment initiated</div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
};

export default AgentDashboard;


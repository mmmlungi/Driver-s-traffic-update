import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { MapPin, Users, MessageSquare, AlertTriangle } from "lucide-react";
import { AreaSelector } from "@/components/AreaSelector";
import { PostFeed } from "@/components/PostFeed";
import { CreatePostDialog } from "@/components/CreatePostDialog";
import boltIcon from "@/assets/bolt-icon.png";
import uberLogo from "@/assets/uber-logo.png";
import indriverLogo from "@/assets/indriver-logo.png";
import boltLogo from "@/assets/bolt-icon.png"

const Index = () => {
    const [selectedArea, setSelectedArea] = useState<string>("");
    const [showCreatePost, setShowCreatePost] = useState(false);

    return (
        <div className="min-h-screen bg-background">
            {/* Header */}
            <header className="border-b bg-card">
                <div className="container mx-auto px-4 py-4">
                    <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                            <div className="h-8 w-8 bg-primary rounded-lg flex items-center justify-center">
                                <Users className="h-5 w-5 text-primary-foreground" />
                            </div>
                            <h1 className="text-xl font-bold">Driver Huddle</h1>
                        </div>
                        <div className="flex items-center space-x-2">
                            <Badge variant="outline" className="text-xs">
                                <MapPin className="h-3 w-3 mr-1" />
                                Johannesburg
                            </Badge>
                            <Button variant="outline" size="sm">Login</Button>
                        </div>
                    </div>
                </div>
            </header>

            <div className="container mx-auto px-4 py-6">
                {/* Supported Platforms */}
                <div className="mb-6">
                    <Card>
                        <CardContent className="p-4">
                            <p className="text-sm font-medium mb-3 text-center">Supporting drivers from all platforms</p>
                            <div className="flex items-center justify-center space-x-6">
                                <img src={boltIcon} alt="Bolt" className="h-8 w-8 object-contain" />
                                <img src={uberLogo} alt="Uber" className="h-6 w-auto object-contain" />
                                <img src={indriverLogo} alt="InDriver" className="h-8 w-8 object-contain" />
                            </div>
                        </CardContent>
                    </Card>
                </div>

                {/* Area Selection */}
                <div className="mb-6">
                    <AreaSelector
                        selectedArea={selectedArea}
                        onAreaChange={setSelectedArea}
                    />
                </div>

                {/* Quick Stats */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                    <Card>
                        <CardContent className="p-4">
                            <div className="flex items-center space-x-2">
                                <AlertTriangle className="h-5 w-5 text-yellow-500" />
                                <div>
                                    <p className="text-sm font-medium">Active Alerts</p>
                                    <p className="text-lg font-bold">3</p>
                                </div>
                            </div>
                        </CardContent>
                    </Card>
                    <Card>
                        <CardContent className="p-4">
                            <div className="flex items-center space-x-2">
                                <Users className="h-5 w-5 text-blue-500" />
                                <div>
                                    <p className="text-sm font-medium">Drivers Available</p>
                                    <p className="text-lg font-bold">12</p>
                                </div>
                            </div>
                        </CardContent>
                    </Card>
                    <Card>
                        <CardContent className="p-4">
                            <div className="flex items-center space-x-2">
                                <MessageSquare className="h-5 w-5 text-green-500" />
                                <div>
                                    <p className="text-sm font-medium">Recent Posts</p>
                                    <p className="text-lg font-bold">28</p>
                                </div>
                            </div>
                        </CardContent>
                    </Card>
                </div>

                {/* Create Post Button */}
                <div className="mb-6">
                    <Button onClick={() => setShowCreatePost(true)} className="w-full md:w-auto">
                        Share Update
                    </Button>
                </div>

                {/* Post Feed */}
                <PostFeed selectedArea={selectedArea} />

                {/* Create Post Dialog */}
                <CreatePostDialog
                    open={showCreatePost}
                    onOpenChange={setShowCreatePost}
                    selectedArea={selectedArea}
                />
            </div>
        </div>
    );
};

export default Index;



